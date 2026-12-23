# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

ASM poller.
"""
from datetime import datetime, timezone
from typing import Union, Optional, Any, Generator

from ..const import CollectionConsts, RequestConsts
from ..generators import Parser, ASMUpdateFeedGenerator
from ..models import ASMGeneratorInfo
from ..utils import Validator
from .base import Poller


__all__ = ["ASMPoller"]


class ASMPoller(Poller):
    """
    Poller is used for requests to ASM API.
    """
    def __init__(self, username, api_key, api_url=RequestConsts.API_URL_ASM):
        # type: (str, str, str) -> None
        """
        :param username: Login.
        :param api_key: API key, generated in your ASM Portal profile.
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
            company_id=None,
            ignore_validation=None,
    ):
        # type: (str, Optional[str], Optional[str], Optional[str], Union[int, str], Union[int, str], Union[str, int], Optional[bool]) -> Generator[Parser, Any, None]
        """
        Creates a generator of :class:`Parser` class objects for the search session
        (feeds are sorted in descending order, **excluding compromised/breached and compromised/reaper**)
        for `collection_name` with set parameters.

        .. warning:: Dates should be in one of these formats: "YYYY-MM-DD", "YYYY-MM-DDThh:mm:ssZ".
        For most collections, limits are set on the server and can't be exceeded.

        :param collection_name: collection to search.
        :param date_from: start date of the search session.
        :param date_to: end date of the search session.
        :param query: query to search during the session.
        :param sequpdate: identification number from which to start the session.
        :param limit: size of the portion in the iteration.
        :param company_id: company ID
        :param ignore_validation: ignore keys and collections validation
        :rtype: Generator[:class:`Parser`]
        """
        session_type = "update"
        generator_info = ASMGeneratorInfo(
            collection_name=collection_name,
            session_type=session_type,
            date_from=date_from,
            date_to=date_to,
            query=query,
            limit=limit,
            keys=self._keys.get(collection_name),
            iocs_keys=self._iocs_keys.get(collection_name),
            ignore_validation=ignore_validation,
            company_id=company_id
        )
        generator_class = ASMUpdateFeedGenerator(self, generator_info, sequpdate=sequpdate, company_id=company_id)
        return generator_class.create_generator()


    def get_seq_update_dict(
            self,
            date=None,
            collection=None,
    ):
        # type: (Optional[str], Optional[str]) -> Any[str, int]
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
        seqUpdate = int(miliseconds)

        if collection:
            return seqUpdate
        else:
            seq_update_dict = {}
            for key in CollectionConsts.ASM_COLLECTIONS_INFO.keys():
                seq_update_dict[key] = seqUpdate
            return seq_update_dict
