# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

ASM feed generator.
"""
import logging
from typing import TYPE_CHECKING, Union, Any, Generator

from ..const import TechnicalConsts
from .base import FeedGenerator, Parser

if TYPE_CHECKING:
    from ..models import ASMGeneratorInfo
    from ..pollers import ASMPoller


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = ["ASMUpdateFeedGenerator"]


class ASMUpdateFeedGenerator(FeedGenerator):
    def __init__(self, poller_object, generator_info, sequpdate, company_id):
        # type: (ASMPoller, ASMGeneratorInfo, Union[int, str, None], Union[int, str, None]) -> None
        super().__init__(poller_object, generator_info)
        self.sequpdate = sequpdate
        self.company_id = company_id
        self.endpoint = f"{self.generator_info.collection_name}/updated"


    def create_generator(self):
        # type: () -> Generator[Parser, Any, None]
        logger.info(f"Starting {self.generator_info.session_type} "
                    f"session for {self.generator_info.collection_name} collection")

        while True:
            self.i += 1
            logger.info(f"Loading {self.i} portion")
            chunk = self.poller_object.send_request(endpoint=self.endpoint, body=self._get_data(), method='POST')
            portion = Parser(chunk, self.generator_info.keys, self.generator_info.iocs_keys)
            logger.info(f"{self.i} portion was loaded")
            if portion.portion_size == 0:
                logger.info(f"{self.generator_info.session_type} session for {self.generator_info.collection_name} "
                            f"collection was finished, loaded {self.total_amount} feeds")
                break
            self.total_amount += portion.portion_size
            self._reset_params(portion)
            yield portion

    def _get_data(self):
        return {
            "companyId": self.company_id,
            "limit": 100,
            "seqUpdate": self.sequpdate
            }

    def _reset_params(self, portion):
        self.sequpdate = portion.sequpdate
        self.generator_info.date_from = None
