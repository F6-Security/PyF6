# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

DRP feed generator.
"""
from typing import TYPE_CHECKING, Union

from .base import FeedGenerator

if TYPE_CHECKING:
    from ..models import DRPGeneratorInfo
    from ..pollers import DRPPoller


__all__ = ["DPRUpdateFeedGenerator"]


class DPRUpdateFeedGenerator(FeedGenerator):

    def __init__(self, poller_object, generator_info, sequpdate):
        # type: (DRPPoller, DRPGeneratorInfo, Union[int, str, None]) -> None
        super().__init__(poller_object, generator_info)
        self.sequpdate = sequpdate
        self.endpoint = f"{self.generator_info.collection_name}"

    def _get_params(self):
        return {
            **super()._get_params(),
            "seqUpdate": self.sequpdate,
            "violationType[]": self.generator_info.violationType,
            "section[]": self.generator_info.section
        }

    def _reset_params(self, portion):
        self.sequpdate = portion.sequpdate
        self.generator_info.date_from = None
