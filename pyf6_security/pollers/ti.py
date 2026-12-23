# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

TI poller.
"""
from typing import Union, Optional, List, Dict, Any, Generator

from ..const import CollectionConsts, RequestConsts
from ..generators import Parser, TIUpdateFeedGenerator, TISearchFeedGenerator
from ..models import TIGeneratorInfo
from ..utils import Validator, ParserHelper
from .base import Poller


__all__ = ["TIPoller"]


class TIPoller(Poller):
    """
    Poller is used for requests to TI API.
    """
    def __init__(self, username, api_key, api_url=RequestConsts.API_URL, **kwargs):
        # type: (str, str, Optional[str], Any) -> None
        """
        :param username: Login for TI product (Portal).
        :param api_key: API key, generated in your TI profile (Portal).
        :param api_url: URL for TI product API (Portal).
        """
        super().__init__(username=username, api_key=api_key, api_url=api_url, **kwargs)

    def create_update_generator(
            self,
            collection_name,
            date_from=None,
            date_to=None,
            query=None,
            sequpdate=None,
            limit=None,
            apply_hunting_rules=None,
            is_tailored=None,
            ignore_validation=None,
            parse_events=False,
            params=None,
    ):
        # type: (str, Optional[str], Optional[str], Optional[str], Union[int, str], Union[int, str], Union[int, str], Union[int, str], Optional[bool], Optional[bool], Optional[Dict[str, Any]]) -> Generator[Parser, Any, None]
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

        :param collection_name: collection to update.
        :param date_from: start date of the update session.
        :param date_to: end date of the update session.
        :param query: query to search during the update session.
        :param sequpdate: identification number from which to start the session.
        :param limit: size of the portion in iteration.
        :param apply_hunting_rules: apply or not client hunting rules to get only filtered data (applicable for public_leak, phishing_group and breached)
        :param is_tailored: apply or not individual reports, which are matching client hunting rules (applicable for apt/threat, hi/threat)
        :param ignore_validation: ignore keys and collections validation
        :param parse_events: used to parse events in the list for CSV table (if we have nested list data, base params will be copied on each row)
        :param params: used to add extra params to the request (ex: {"tags[filterSpam][]": 1})
        :rtype: Generator[:class:`Parser`]
        """
        session_type = "update"
        generator_info = TIGeneratorInfo(
            collection_name=collection_name,
            session_type=session_type,
            date_from=date_from,
            date_to=date_to,
            query=query,
            limit=limit,
            apply_hunting_rules=apply_hunting_rules,
            is_tailored=is_tailored,
            keys=self._keys.get(collection_name),
            iocs_keys=self._iocs_keys.get(collection_name),
            ignore_validation=ignore_validation,
            parse_events=parse_events,
            params=params,
        )
        generator_class = TIUpdateFeedGenerator(self, generator_info, sequpdate=sequpdate)
        return generator_class.create_generator()

    def create_search_generator(
            self,
            collection_name,
            date_from=None,
            date_to=None,
            query=None,
            limit=None,
            apply_hunting_rules=None,
            is_tailored=None,
            ignore_validation=None,
            parse_events=False,
            params=None,
    ):
        # type: (str, Optional[str], Optional[str], Optional[str], Union[int, str], Union[int, str], Union[int, str], Optional[bool], Optional[bool], Optional[Dict[str, Any]]) -> Generator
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
        :param limit: size of the portion in the iteration.
        :param apply_hunting_rules: apply or not client hunting rules to get only filtered data (applicable for public_leak, phishing_group and breached)
        :param is_tailored: apply or not individual reports, which are matching client hunting rules (applicable for apt/threat, hi/threat)
        :param ignore_validation: ignore keys and collections validation
        :param parse_events: used to parse events in the list for CSV table (if we have nested list data, base params will be copied on each row)
        :param params: used to add extra params to the request (ex: {"tags[filterSpam][]": 1})
        :rtype: Generator[:class:`Parser`]
        """
        session_type = "search"
        generator_info = TIGeneratorInfo(
            collection_name=collection_name,
            session_type=session_type,
            date_from=date_from,
            date_to=date_to,
            query=query,
            limit=limit,
            apply_hunting_rules=apply_hunting_rules,
            is_tailored=is_tailored,
            keys=self._keys.get(collection_name),
            iocs_keys=self._iocs_keys.get(collection_name),
            ignore_validation=ignore_validation,
            parse_events=parse_events,
            params=params,
        )
        generator_class = TISearchFeedGenerator(self, generator_info)
        return generator_class.create_generator()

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

    def search_file_in_threats(self, collection_name, feed_id, file_id):
        # type: (str, str, str) -> bytes
        """
        Searches for a file with the `file_id` in the collection with `collection_name` in the feed with `feed_id`.

        .. warning:: `Collection_name` should be apt/threat or hi/threat.

        :param collection_name: in what collection to search.
        :param feed_id: id of feed with a file to search.
        :param file_id: if of file to search.
        """
        Validator.validate_collection_name(collection_name)
        endpoint = f"{collection_name}/{feed_id}/file/{file_id}"
        binary_file = self.send_request(endpoint=endpoint, params={}, decode=False)
        return binary_file

    def execute_action_by_id(self, collection_name, feed_id, action, request_params=None, decode=True):
        # type: (str, str, str, Optional[Dict], Optional[bool]) -> List[Dict[str, Any]]
        """
        Executes `action` for the feed with `feed_id` in collection `collection_name`.

        :param collection_name: in what collection to search.
        :param feed_id: id of feed to search.
        :param action: action to execute (part of REST resource after "action/")
        :param request_params: dict of params to send with this request (e.g.: {"url_id": "1342312"})
        :param decode: True to get data in JSON format, False to get raw content
        """
        Validator.validate_collection_name(collection_name)
        if action[0] == "/":
            action = action[1::]
        endpoint = f"{collection_name}/{feed_id}/action/{action}"
        response = self.send_request(endpoint=endpoint, params=request_params, decode=decode)
        return response

    def global_search(self, query):
        # type: (str) -> List[Dict[str, Any]]
        """
        Global search across all collections with a provided ` query `, returns dict
        with information about the collection, count, etc.

        :param query: query to search for.
        """
        endpoint = "search"
        response = self.send_request(endpoint=endpoint, params={"q": query})
        return response

    def graph_ip_search(self, query):
        # type: (str) -> List[Dict[str, Any]]
        """
        Graph IP search returns WHOIS information from Graph API

        :param query: query to search for.
        """

        endpoint = "utils/graph/ip"
        response = self.send_request(endpoint=endpoint, params={"ip": query})
        return response

    def graph_domain_search(self, query):
        # type: (str) -> List[Dict[str, Any]]
        """
        Graph domain search returns WHOIS information from Graph API

        :param query: query to search for.
        """

        endpoint = "utils/graph/domain"
        response = self.send_request(endpoint=endpoint, params={"domain": query})
        return response

    def get_seq_update_dict(self, date=None, collection=None, apply_hunting_rules=None):
        # type: (Optional[str], Optional[str], Union[int, str]) -> Dict[str, int]
        """
        Gets dict with `seqUpdate` key for each collection from the server based on the provided date, collection name or
        hunting rules. If the date is not provided, returns dict for the current day.

        .. warning:: Date should be in "YYYY-MM-DD" format.

        :param date: defines the start date to get seqUpdate.
        :param collection: filter by collection name
        :param apply_hunting_rules: apply or not client hunting rules to get only filtered data (applicable for public_leak, phishing_group and breached)
        :return: dict with collection names in keys and seq updates in values.
        """
        if date:
            Validator.validate_date_format(date=date, formats=["%Y-%m-%d"])

        endpoint = "sequence_list"
        if collection:
            Validator.validate_collection_name(collection_name=collection)
            params = {"date": date, "collection": collection, "apply_hunting_rules": apply_hunting_rules}
        else:
            params = {"date": date, "apply_hunting_rules": apply_hunting_rules}
        buffer_dict = self.send_request(endpoint=endpoint, params=params).get("list")
        seq_update_dict = {}
        for key in CollectionConsts.TI_COLLECTIONS_INFO.keys():
            if key in buffer_dict.keys():
                seq_update_dict[key] = buffer_dict[key]
        return seq_update_dict

    def get_available_collections(self):
        # type: () -> List[str]
        """
        Returns a list of available collections.
        """
        endpoint = 'user/granted_collections'
        collections_dict = self.send_request(endpoint=endpoint, params={})
        parsed_collections = ParserHelper.find_element_by_key(collections_dict, 'collection')

        collections_list = []
        for col in CollectionConsts.TI_COLLECTIONS_INFO.keys():
            if col in parsed_collections:
                collections_list.append(col)
        for col in CollectionConsts.ONLY_SEARCH_COLLECTIONS:
            if col in parsed_collections:
                collections_list.append(col)

        return collections_list

    def get_hunting_rules_collections(self):
        """
        Returns a list of collections with hunting rules.
        """
        endpoint = 'user/granted_collections'
        response = self.send_request(endpoint=endpoint, params={})
        filtered_collections = []
        for item in response:
            if item.get("huntingRulesUsed"):
                collection_name = item.get('collection')
                if collection_name in CollectionConsts.TI_COLLECTIONS_INFO.keys() or \
                        collection_name in CollectionConsts.ONLY_SEARCH_COLLECTIONS:
                    filtered_collections.append(collection_name)
        return filtered_collections
