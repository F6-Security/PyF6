# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

DRP poller.
"""
from datetime import datetime, timezone
import logging
from typing import TYPE_CHECKING, Union, Optional, List, Dict, Any, Generator

from ..const import CollectionConsts, RequestConsts, TechnicalConsts
from ..exception import InputException
from ..generators import Parser, DPRUpdateFeedGenerator
from ..models import DRPGeneratorInfo
from ..utils import Validator
from .base import Poller

if TYPE_CHECKING:
    from typing import Literal


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = ["DRPPoller"]


class DRPPoller(Poller):
    """
    Poller is used for requests to DRP API.
    """
    def __init__(self, username, api_key, api_url=RequestConsts.API_URL_DRP):
        # type: (str, str, str) -> None
        """
        :param username: Login.
        :param api_key: API key, generated in your DRP Portal profile.
        """
        super().__init__(username=username, api_key=api_key, api_url=api_url)

    def create_update_generator(
            self,
            collection_name,
            date_from=None,
            date_to=None,
            query=None,
            sequpdate=None,
            limit=None,
            violation_type=None,
            section=None,
            ignore_validation=None,
    ):
        # type: (str, Optional[str], Optional[str], Optional[str], Union[int, str], Union[int, str], Union[List[int], List[str]], Union[List[int], List[str]], Optional[bool]) -> Generator[Parser, Any, None]
        """
        Creates a generator of :class:`Parser` class objects for an update session
        (feeds are sorted in ascending order) for `collection_name` with set parameters.
        `sequpdate` allows you to receive all relevant feeds. Such a request uses the sequpdate parameter,
        you will receive a portion of feeds that starts with the next `sequpdate` parameter for the current collection.
        For all feeds in the Threat Intelligence continuous numbering is carried out.
        For example, the `sequpdate` equal to 1999998 can be in the `compromised/accounts` collection,
        and a feed with sequpdate equal to 1999999 can be in the `attacks/ddos` collection.
        If item updates (for example, if new attacks were associated with existing APT by our specialists or tor node
        has been detected as active again), the item gets a new parameter, and it automatically rises in the database
        and "becomes relevant" again.

        .. warning:: Dates should be in one of these formats: "YYYY-MM-DD", "YYYY-MM-DDThh:mm:ssZ".
        For most collections, limits are set on the server and can't be exceeded.

        :param violation_type: 1 - scam; 2 - counterfeit
        :param section: 1 - Web; 2 - Mobile apps; 3 - Marketplace; 4 - Social networks; 5 - Advertising; 6 - Instant messengers
        :param collection_name: collection to update.
        :param date_from: start date of the update session.
        :param date_to: end date of the update session.
        :param query: query to search during the update session.
        :param sequpdate: identification number from which to start the session.
        :param limit: size of the portion in iteration.
        :param ignore_validation: ignore keys and collections validation
        :rtype: Generator[:class:`Parser`]
        """
        session_type = "update"
        generator_info = DRPGeneratorInfo(
            collection_name=collection_name,
            session_type=session_type,
            date_from=date_from,
            date_to=date_to,
            query=query,
            limit=limit,
            keys=self._keys.get(collection_name),
            iocs_keys=self._iocs_keys.get(collection_name),
            ignore_validation=ignore_validation,
            violationType=violation_type,
            section=section,
        )
        generator_class = DPRUpdateFeedGenerator(self, generator_info, sequpdate=sequpdate)
        return generator_class.create_generator()

    def get_seq_update_dict(self, date=None, collection=None):
        # type: (Optional[str], Optional[str]) -> Dict[str, int]
        """
        Gets dict with `seqUpdate` key for each collection from the server based on the provided date, collection name or
        hunting rules. If a date is not provided, returns dict for the current day.

        .. warning:: Date should be in "YYYY-MM-DD" format.

        :param date: defines the start date to get seqUpdate.
        :param collection: filter by collection name
        :return: dict with collection names in keys and seq updates in values.
        """
        if date:
            Validator.validate_date_format(date=date, formats=["%Y-%m-%d"])

        # timestamp = datetime.fromisoformat(date).replace(tzinfo=timezone.utc).timestamp()
        # fmt_str = r"%Y-%m-%dT%H:%M:%S.%f"

        # replaces the fromisoformat, not available in python 3.6
        fmt_str = r"%Y-%m-%d"
        timestamp = datetime.strptime(date, fmt_str).replace(tzinfo=timezone.utc).timestamp()

        seconds = datetime.fromtimestamp(timestamp, tz=timezone.utc).timestamp()
        miliseconds = seconds * 1000
        microseconds = miliseconds * 1000
        seqUpdate = int(microseconds)

        seq_update_dict = {}
        for key in CollectionConsts.DRP_COLLECTIONS_INFO.keys():
            seq_update_dict[key] = seqUpdate
        return seq_update_dict

    def search_feed_by_id(self, collection_name, feed_id):
        # type: (str, str) -> Parser
        """
        WARNING: please check if the collection supports this feature before use it in production code.

        Searches for a feed with the `feed_id` in the collection with `collection_name`.

        :param collection_name: in what collection to search.
        :param feed_id: id of feed to search.
        :rtype: :class:`Parser`
        """
        Validator.validate_collection_name(collection_name)
        endpoint = f"{collection_name}/{feed_id}"
        chunk = self.send_request(endpoint=endpoint, params={})
        portion = Parser(chunk, self._keys.get(collection_name, []),
                         self._iocs_keys.get(collection_name, []))
        return portion

    def change_status(self, feed_id, status):
        # type: (str, Literal['approve', 'reject']) -> None
        collection_name = "violation"

        response = self.search_feed_by_id(collection_name=collection_name, feed_id=feed_id)
        if response.raw_dict.get('status') == 'detected' and response.raw_dict.get('approveState') == 'under_review':
            endpoint = 'violation/change-approve'
            if status not in ("approve", "reject"):
                raise InputException("Wrong status input, it should be 'approve' or 'reject'.")
            body = {
                "violationId": feed_id,
                "approve": status
            }
            self.send_request(endpoint=endpoint, method="POST", body=body)
        else:
            logger.exception(AttributeError("Can not change the status of the selected feed"))
