# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

TI feed generators: update and search sessions.
"""
import logging
from typing import TYPE_CHECKING, Union, Any, Generator

from ..const import TechnicalConsts
from ..utils import Validator
from .base import FeedGenerator, Parser

if TYPE_CHECKING:
    from ..models import TIGeneratorInfo
    from ..pollers import TIPoller


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = ["TIUpdateFeedGenerator", "TISearchFeedGenerator"]


class TIUpdateFeedGenerator(FeedGenerator):
    def __init__(self, poller_object, generator_info, sequpdate):
        # type: (TIPoller, TIGeneratorInfo, Union[int, str, None]) -> None
        super().__init__(poller_object, generator_info)
        self.sequpdate = sequpdate
        self.endpoint = f"{self.generator_info.collection_name}/updated"

    def _get_params(self):
        return {
            **super()._get_params(),
            "seqUpdate": self.sequpdate,
            "apply_hunting_rules": self.generator_info.apply_hunting_rules,
            "is_tailored": self.generator_info.is_tailored,
            **self.generator_info.params,
        }

    def _reset_params(self, portion):
        self.sequpdate = portion.sequpdate
        self.generator_info.date_from = None

    def create_generator(self):
        # type: () -> Generator[Parser, Any, None]
        logger.info(f"Starting {self.generator_info.session_type} "
                    f"session for {self.generator_info.collection_name} collection")
        while True:
            self.i += 1
            logger.info(f"Loading {self.i} portion")
            chunk = self.poller_object.send_request(endpoint=self.endpoint, params=self._get_params())

            if self.generator_info.parse_events and Validator.validate_group_collections(self.generator_info.collection_name):
                expanded_data = {
                    "count": chunk.get("count"),
                    "seqUpdate": chunk.get("seqUpdate"),
                    "items": []
                }
                for item in chunk["items"]:
                    events = item.get("events", [])
                    if events:
                        for event in events:
                            expanded_event = dict(item)
                            expanded_event["events"] = [event]
                            expanded_data["items"].append(expanded_event)
                    else:
                        expanded_data["items"].append(item)
                chunk = expanded_data

            portion = Parser(chunk, self.generator_info.keys, self.generator_info.iocs_keys)
            logger.info(f"{self.i} portion was loaded")
            if portion.portion_size == 0:
                logger.info(f"{self.generator_info.session_type} session for {self.generator_info.collection_name} "
                            f"collection was finished, loaded {self.total_amount} feeds")
                break
            self.total_amount += portion.portion_size
            self._reset_params(portion)
            yield portion


class TISearchFeedGenerator(FeedGenerator):
    def __init__(self, poller_object, generator_info):
        # type: (TIPoller, TIGeneratorInfo) -> None
        super().__init__(poller_object, generator_info)
        self.result_id = None

    def _get_params(self):
        return {
            **super()._get_params(),
            "resultId": self.result_id,
            "apply_hunting_rules": self.generator_info.apply_hunting_rules,
            **self.generator_info.params,
        }

    def _reset_params(self, portion):
        self.result_id = portion._result_id
        self.generator_info.date_from, self.generator_info.date_to, self.generator_info.query = None, None, None

    def create_generator(self):
        # type: () -> Generator[Parser, Any, None]
        logger.info(f"Starting {self.generator_info.session_type} "
                    f"session for {self.generator_info.collection_name} collection")

        while True:
            self.i += 1
            logger.info(f"Loading {self.i} portion")
            chunk = self.poller_object.send_request(endpoint=self.endpoint, params=self._get_params())

            if self.generator_info.parse_events and Validator.validate_group_collections(self.generator_info.collection_name):
                expanded_data = {
                    "count": chunk.get("count"),
                    "resultId": chunk.get("resultId"),
                    "items": []
                }
                for item in chunk["items"]:
                    events = item.get("events", [])
                    if events:
                        for event in events:
                            expanded_event = dict(item)
                            expanded_event["events"] = [event]
                            expanded_data["items"].append(expanded_event)
                    else:
                        expanded_data["items"].append(item)
                chunk = expanded_data

            portion = Parser(chunk, self.generator_info.keys, self.generator_info.iocs_keys)
            logger.info(f"{self.i} portion was loaded")
            if portion.portion_size == 0:
                logger.info(f"{self.generator_info.session_type} session for {self.generator_info.collection_name} "
                            f"collection was finished, loaded {self.total_amount} feeds")
                break
            self.total_amount += portion.portion_size
            self._reset_params(portion)
            yield portion
