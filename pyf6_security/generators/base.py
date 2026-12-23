# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Base feed generator (pagination loop) and Parser (API response wrapper).
"""
import json
import logging
from typing import TYPE_CHECKING, Union, Optional, List, Dict, Any, Generator, Tuple

from ..const import TechnicalConsts
from ..exception import ParserException
from ..utils import Validator, ParserHelper

if TYPE_CHECKING:
    from ..models import TIGeneratorInfo, DRPGeneratorInfo, ASMGeneratorInfo
    from ..pollers import TIPoller, DRPPoller, ASMPoller


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = ["FeedGenerator", "Parser"]


class FeedGenerator(object):
    """
    Base Feed Generator class
    """
    def __init__(self, poller_object, generator_info):
        # type: (Union[TIPoller, DRPPoller, ASMPoller], Union[TIGeneratorInfo, DRPGeneratorInfo, ASMGeneratorInfo]) -> None
        self.i = 0
        self.total_amount = 0
        self.poller_object = poller_object
        self.generator_info = generator_info
        self.endpoint = self.generator_info.collection_name

    def _get_params(self):
        return {
            'df': self.generator_info.date_from,
            'dt': self.generator_info.date_to,
            'q': self.generator_info.query,
            'limit': self.generator_info.limit,
            # 'apply_hunting_rules': self.generator_info.apply_hunting_rules
        }

    def _reset_params(self, portion):
        pass

    def create_generator(self):
        # type: () -> Generator[Parser, Any, None]
        logger.info(f"Starting {self.generator_info.session_type} "
                    f"session for {self.generator_info.collection_name} collection")

        while True:
            self.i += 1
            logger.info(f"Loading {self.i} portion")
            chunk = self.poller_object.send_request(endpoint=self.endpoint, params=self._get_params())
            portion = Parser(chunk, self.generator_info.keys, self.generator_info.iocs_keys)
            logger.info(f"{self.i} portion was loaded")
            if portion.portion_size == 0:
                logger.info(f"{self.generator_info.session_type} session for {self.generator_info.collection_name} "
                            f"collection was finished, loaded {self.total_amount} feeds")
                break
            self.total_amount += portion.portion_size
            self._reset_params(portion)
            yield portion


class Parser(object):
    """
    An object that handles raw JSON with various methods.
    """

    def __init__(self, chunk, keys, iocs_keys):
        # type: (Dict, Dict[Any, str], Dict[str, str]) -> None
        """
        :param chunk: data portion.
        :param keys: fields to find in the portion.
        :param iocs_keys: IOCs to find in the portion.
        """
        self.raw_dict = chunk
        self.raw_json = json.dumps(chunk)
        self.iocs_keys = iocs_keys
        self.keys = keys
        self.count = self.raw_dict.get('count', self.raw_dict.get('total', None))
        self.portion_size = len(self._return_items_list())
        self.sequpdate = self.raw_dict.get('seqUpdate', None)
        self._result_id = self.raw_dict.get('resultId', None)

    def _return_items_list(self):
        if self.count is not None:
            raw_dict = self.raw_dict.get('items', {})
        else:
            raw_dict = [self.raw_dict]
        return raw_dict

    def _keys_exist(self, feed, keys_road):
        # type: (Dict, List[str]) -> bool

        for k in keys_road:
            feed = feed.get(k, {})

        if feed:
            return True
        return False

    def _keys_found(self, feed, keys_road, check_list):
        # type: (Dict, List[str], List[str]) -> bool

        for k in keys_road:
            feed = feed.get(k, {})

        if isinstance(feed, list):
            raise ValueError("Value to check should be String not List.")

        if check_list:
            if feed in check_list:
                return True
        return False

    def parse_portion(
            self,
            keys=None,
            as_json=False,
            filter_map=None,
            ignore=False,
            check_existence=False,
            **kwargs
    ):
        # type: (Optional[Dict[Any, str]], Optional[bool], List[Tuple[str, List]], bool, bool, dict) -> Union[str, List[Dict[Any, Any]]]
        """
        Returns the parsed portion list of feeds using keys provided for the current collection.
        Every dict in the list is a single parsed feed.

        :param keys: if provided, override base keys set in the poller.
        :param as_json: if True returns a portion in JSON format.
        :param filter_map: filter to **ignore**/**accept-only** feeds which contain values in filter_map.
        Depends on the **ignore** flag.
        :param ignore: flag to ignore values in filter_map. By default, set to False.
        :param check_existence: flag to check the existence of a key in filter_map. By default, set to False.
        """

        if not self.keys and not keys:
            raise ParserException("You didn't provide any keys for parsing portion.")
        if keys:
            Validator.validate_set_keys_input(keys)
        parsed_portion = []
        raw_dict = self._return_items_list()
        for feed in raw_dict:

            scip_flag = False

            # Filter logic, which depends on args: filter_map, ignore and check_existence
            if filter_map:
                for _filter in filter_map:

                    _keys_road = _filter[0].split(".")
                    _check_list = _filter[1]

                    if ignore:
                        # if ignore flag is True -> ignore keys from check_list
                        if self._keys_found(feed=feed, keys_road=_keys_road, check_list=_check_list):
                            scip_flag = True
                            continue
                    elif check_existence:
                        # if check_existence flag is True -> accept only if key_road not null
                        if not self._keys_exist(feed=feed, keys_road=_keys_road):
                            scip_flag = True
                            continue
                    else:
                        # if ignore flag is False -> accept only keys from check_list
                        if not self._keys_found(feed=feed, keys_road=_keys_road, check_list=_check_list):
                            scip_flag = True
                            continue

                # scip feed if keys
                if scip_flag:
                    continue

            _keys = keys if keys else self.keys
            parsed_dict = ParserHelper.find_by_template(feed, _keys, **kwargs)
            parsed_portion.append(parsed_dict)

        if as_json:
            return json.dumps(parsed_portion)
        return parsed_portion

    def bulk_parse_portion(self, keys_list, as_json=False):
        # type: (List[Dict[Any, str]], Optional[bool]) -> Union[str, List[List[Dict[Any, Any]]]]
        """
        Parses feeds in the portion using every key's dict in the list.
        Every feed in the parsed portion will be presented as a list with parsed dicts for every key's dict.

        :param keys_list: list of keys dicts you want in return.
        :param as_json: if True returns the portion in JSON format.
        """
        parsed_portion = []
        for keys in keys_list:
            parsed_portion.append(self.parse_portion(keys=keys))
        parsed_portion = [list(a) for a in zip(*parsed_portion)]

        if as_json:
            return json.dumps(parsed_portion)
        return parsed_portion

    def get_iocs(
            self,
            keys=None,
            as_json=False,
            filter_map=None,
            ignore=False,
            check_existence=False
    ):
        # type: (Optional[Dict], Optional[bool], List[Tuple[str, List]], bool, bool) -> Union[str, Dict[str, List]]
        """
        Returns parsed portion dict of feeds using ioc_keys provided for the current collection.
        Keys are fields to search for the current collection; values are a list of gathered IOCs for the current portion.

        :param keys: if provided, override base iocs_keys set in poller.
        :param as_json: if True returns IOCs in JSON format.
        :param filter_map: filter to **ignore**/**accept-only** feeds which contain values in filter_map. Depends on the **ignore** flag.
        :param ignore: flag to ignore values in filter_map. By default, set to False.
        :param check_existence: flag to check the existence of a key in filter_map. By default, set to False.
        """
        if not self.iocs_keys and not keys:
            raise ParserException("You didn't provide any keys for getting IOCs.")
        if keys:
            Validator.validate_set_iocs_keys_input(keys)
            iocs_keys = keys
        else:
            iocs_keys = self.iocs_keys
        iocs_dict = {}
        raw_dict = self._return_items_list()
        for key, value in iocs_keys.items():
            iocs = []
            for feed in raw_dict:

                scip_flag = False

                # Filter logic, which depends on args: filter_map, ignore and check_existence
                if filter_map:
                    for _filter in filter_map:

                        _keys_road = _filter[0].split(".")
                        _check_list = _filter[1]

                        if ignore:
                            # if ignore flag is True -> ignore keys from check_list
                            if self._keys_found(feed=feed, keys_road=_keys_road, check_list=_check_list):
                                scip_flag = True
                                continue
                        elif check_existence:
                            # if check_existence flag is True -> accept only if key_road not null
                            if not self._keys_exist(feed=feed, keys_road=_keys_road):
                                scip_flag = True
                                continue
                        else:
                            # if ignore flag is False -> accept only keys from check_list
                            if not self._keys_found(feed=feed, keys_road=_keys_road, check_list=_check_list):
                                scip_flag = True
                                continue

                    # scip feed if keys
                    if scip_flag:
                        continue

                ioc = ParserHelper.find_element_by_key(obj=feed, key=value)
                iocs.extend(ParserHelper.unpack_iocs(ioc))

            iocs_dict[key] = iocs

        if as_json:
            return json.dumps(iocs_dict)
        return iocs_dict
