# -*- encoding: utf-8 -*-
"""
Copyright (c) 2023 - present by F6
"""
import time
import logging
from datetime import datetime, timedelta
from typing import Any

from ..exception import (
    ConnectionException, ParserException, InputException,
    FileTypeError, EmptyCredsError, MissingKeyError,
    BadProtocolError, EmptyDataError
)
from ..pollers import TIPoller, DRPPoller
from .adapter_utils import Validator, ConfigParser, FileHandler


logger = logging.getLogger(__name__)


class TIPlaybookAdapter:
    """
    TI Playbook Adapter
    """
    _mapping_config: dict = None  # JSON
    _poller: TIPoller = None

    def __init__(self, creds_dict, proxies, config_obj, collections, mapping_config, api_url=None):
        # type: (dict, dict, Any, list, dict, str) -> None
        self._ti_creds_dict = creds_dict
        self._proxies = proxies
        self.config = config_obj
        self.collections = collections

        self._api_url = api_url
        self._mapping_config = mapping_config

        self._cp = ConfigParser()

    def _set_up_poller(self, poller_obj):

        # Validate configs
        Validator.validate_keys(self._mapping_config)

        # Get TI creds
        _ti_creds = self._cp.get_creds(config=self._ti_creds_dict)

        # Init mr poller
        if self._api_url:
            _mr_poller = poller_obj(
                username=_ti_creds.USERNAME.value,
                api_key=_ti_creds.API_KEY.value,
                api_url=self._api_url
            )
        else:
            _mr_poller = poller_obj(
                username=_ti_creds.USERNAME.value,
                api_key=_ti_creds.API_KEY.value
            )

        # Add TLS certificate check and proxy settings
        _mr_poller.set_verify(True)
        if self._proxies:
            _mr_poller.set_proxies(self._proxies)

        # Set User-Agent
        _mr_poller.set_product(
            product_type=self.config.PRODUCT_TYPE,
            product_name=self.config.PRODUCT_NAME,
            product_version=self.config.PRODUCT_VERSION,
            integration_name=self.config.INTEGRATION,
            integration_version=self.config.INTEGRATION_VERSION
        )

        # Set mapping keys for collections
        for col in self.collections:
            keys = self._mapping_config.get(col, None)
            _mr_poller.set_keys(
                collection_name=col,
                keys=keys
            )

        return _mr_poller

    def get_poller_object(self):
        self._poller = self._set_up_poller(poller_obj=TIPoller)
        return self._poller

    @staticmethod
    def get_default_date(days=3):
        return (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")

    def send_request(self, endpoint, params, decode=True, **kwargs):
        if self._poller is None:
            self.get_poller_object()
        return self._poller.send_request(endpoint=endpoint, params=params, decode=decode, **kwargs)


class DRPPlaybookAdapter(TIPlaybookAdapter):
    """
    DRP Playbook Adapter
    """
    _mapping_config: dict = None  # JSON
    _poller: DRPPoller = None

    def get_poller_object(self):
        # type: () -> DRPPoller
        self._poller = self._set_up_poller(poller_obj=DRPPoller)
        return self._poller


class TIAdapter:
    """
    TI Adapter

    Help to set up a poller and create a generator to manipulate with API feeds

    Requires a Config object with the next fields:

        PRODUCT_TYPE =
        PRODUCT_NAME =
        PRODUCT_VERSION =
        INTEGRATION =
        INTEGRATION_VERSION =

        CONFIG_YML =
        CONFIG_JSON =
    """
    _enabled_collections: list = None
    _endpoints_config: dict = None  # YAML
    _mapping_config: dict = None  # JSON

    _poller: TIPoller = None

    def __init__(self, ti_creds_dict, proxies, config_obj, api_url=None, ssl_verify=True, **kwargs):
        self._ti_creds_dict = ti_creds_dict
        self._proxies = proxies
        self.config = config_obj

        # self._poller = None
        self._api_url = api_url
        self.ssl_verify = ssl_verify
        self.kwargs = kwargs

        self._fh = FileHandler()
        self._cp = ConfigParser()

        self.config_yml = self.config.CONFIG_YML
        self.config_json = self.config.CONFIG_JSON

    def _set_up_poller(self):

        # Read configs before run
        self._endpoints_config = self._fh.read_yaml_config(config=self.config_yml)
        self._mapping_config = self._fh.read_json_config(config=self.config_json)

        # Validate configs
        Validator.validate_collections(self._endpoints_config)
        Validator.validate_keys(self._mapping_config)

        # Get enabled collections
        self._enabled_collections = self._cp.get_enabled_collections(self._endpoints_config)

        # Get TI creds
        _ti_creds = self._cp.get_creds(self._ti_creds_dict)

        # Init mr poller
        if self._api_url:
            _mr_poller = TIPoller(
                username=_ti_creds.USERNAME.value,
                api_key=_ti_creds.API_KEY.value,
                api_url=self._api_url,
                **self.kwargs
            )
        else:
            _mr_poller = TIPoller(
                username=_ti_creds.USERNAME.value,
                api_key=_ti_creds.API_KEY.value,
                **self.kwargs
            )

        # Add TLS certificate check and proxy settings
        _mr_poller.set_verify(self.ssl_verify)
        if self._proxies:
            _mr_poller.set_proxies(self._proxies)

        _mr_poller.set_product(
            product_type=self.config.PRODUCT_TYPE,
            product_name=self.config.PRODUCT_NAME,
            product_version=self.config.PRODUCT_VERSION,
            integration_name=self.config.INTEGRATION,
            integration_version=self.config.INTEGRATION_VERSION
        )

        return _mr_poller

    def _get_collection_date(self, collection):
        # Get collection default date
        _current_date = self._endpoints_config. \
            get("collections"). \
            get(collection). \
            get("default_date")
        if not _current_date:
            _default_date = (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d")
            _current_date = _default_date

        return _current_date

    def _get_collection_seq_update(self, collection, current_date):
        # Get collection sequence update number
        _current_seq_update = self._endpoints_config. \
            get("collections"). \
            get(collection). \
            get("seqUpdate", None)

        _collection_keys = self._endpoints_config. \
            get("collections"). \
            get(collection).keys()

        if "seqUpdate" not in _collection_keys:
            return _current_seq_update

        # Get dict of seqUpdate for all collections
        if _current_seq_update is None:
            _seq_update_dict = self._poller.get_seq_update_dict(date=current_date, collection=collection)
            _current_seq_update = _seq_update_dict.get(collection, None)

        return _current_seq_update

    def _get_collection_param(self, collection, param_name):
        # Extract param value from endpoints_config
        _current_param = self._endpoints_config. \
            get("collections"). \
            get(collection). \
            get(param_name, None)

        if not _current_param:
            return None
        return _current_param

    def _set_poller(self):
        self._poller = self._set_up_poller()

    def _set_collection_keys(self, collection, keys):
        # Set finder keys
        self._poller.set_keys(
            collection_name=collection,
            keys=keys
        )
        self._poller.set_iocs_keys(
            collection_name=collection,
            keys=keys
        )

    def _save_collection_info(self, collection, seq_update, date):
        # Save sequence update number and default date to config
        prepared_data = {
            "seqUpdate": seq_update,
            "default_date": date
        }

        self._fh.save_collection_info(
            config=self.config_yml,
            collection=collection,
            **prepared_data
        )

    def _save_collection_date(self, collection, date):
        # Save sequence update number and default date to config
        prepared_data = {
            "default_date": date
        }

        self._fh.save_collection_info(
            config=self.config_yml,
            collection=collection,
            **prepared_data
        )

    def _save_collection_sequpdate(self, collection, seq_update):
        # Save sequence update number and default date to config
        prepared_data = {
            "seqUpdate": seq_update
        }

        self._fh.save_collection_info(
            config=self.config_yml,
            collection=collection,
            **prepared_data
        )

    def _create_generator(self, collection, **kwargs):
        try:
            # pop (not get): these are control flags for this method only and must not
            # be forwarded into the poller generators, whose signatures reject them.
            save_date = kwargs.pop("save_date", None)
            save_sequpdate = kwargs.pop("save_sequpdate", None)

            keys = self._mapping_config.get(collection, None)
            current_date = self._get_collection_date(collection)
            current_seq_update = self._get_collection_seq_update(collection, current_date)

            params = {
                "limit": self._get_collection_param(collection, "limit"),
                "date_from": self._get_collection_param(collection, "date_from"),
                "date_to": self._get_collection_param(collection, "date_to"),
                "query": self._get_collection_param(collection, "query"),
                "apply_hunting_rules": self._get_collection_param(collection, "apply_hunting_rules"),
            }
            config_kwargs = {k: v for k, v in (params or {}).items() if v}
            kwargs.update(config_kwargs)

            self._set_collection_keys(collection, keys)

            # Create Search Generator or Update Generator based on seqUpdate
            if current_seq_update is None:
                logger.info("{}  {}  {}".format(current_date, collection, current_seq_update))
                logger.exception("There is no data for last three days. Please increase {} default date!".format(
                    collection))
                logger.exception("Also check please access to this collections at Treat Intelligence!")

                generator = self._poller.create_search_generator(
                    collection_name=collection,
                    **kwargs
                )

                return generator

            else:
                logger.info("{}  {}  {}".format(current_date, collection, current_seq_update))

                generator = self._poller.create_update_generator(
                    collection_name=collection,
                    sequpdate=current_seq_update,
                    **kwargs
                )

                if save_date is None and save_sequpdate is None:
                    self._save_collection_info(collection, current_seq_update, current_date)
                if save_date is True:
                    self._save_collection_date(collection, current_date)
                if save_sequpdate is True:
                    self._save_collection_sequpdate(collection, current_seq_update)

                return generator

        except InputException:
            logger.exception("Wrong input.")
            return None
        except ConnectionException:
            logger.exception("Connection error.")
            return None
        except ParserException:
            logger.exception("Parsing error.")
            return None
        except (
                FileTypeError,
                EmptyCredsError,
                MissingKeyError,
                BadProtocolError,
                EmptyDataError,
                InputException
        ):
            logger.exception("Flaskyti error.")
            return None
        except Exception as e:
            logger.exception("Strange error: {0}".format(e))
            return None

    def create_generators(self, sleep_amount, **kwargs):
        self._set_poller()
        generator_list = list()

        logger.info('──── GATHER INFO')
        try:
            for slashed_collection_name in self._enabled_collections:
                time.sleep(sleep_amount)
                generator = self._create_generator(
                    slashed_collection_name,
                    **kwargs
                )
                generator_list.append((
                    slashed_collection_name,
                    generator
                ))

        except Exception:
            logger.exception("Error while creating generators")
        finally:
            if self._poller:
                self._poller.close_session()

        logger.info('──── GENERATOR CREATED')
        return generator_list

    def send_request(self, endpoint, params, decode=True, **kwargs):
        return self._poller.send_request(endpoint=endpoint, params=params, decode=decode, **kwargs)


class DRPAdapter(TIAdapter):

    """
    DRP Adapter

    Help to set up a poller and create a generator to manipulate with API feeds

    Requires a Config object with the next fields:

        PRODUCT_TYPE =
        PRODUCT_NAME =
        PRODUCT_VERSION =
        INTEGRATION =
        INTEGRATION_VERSION =

        CONFIG_YML =
        CONFIG_JSON =
    """

    def __init__(self, creds_dict, proxies, config_obj, api_url=None):
        super(DRPAdapter, self).__init__(creds_dict, proxies, config_obj, api_url=api_url)

    def create_generators(self, sleep_amount, **kwargs):
        self._set_poller()
        generator_list = list()

        logger.info('──── GATHER INFO')
        try:
            for slashed_collection_name in self._enabled_collections:
                if slashed_collection_name != "violation/list":
                    continue

                time.sleep(sleep_amount)
                generator = self._create_generator(
                    slashed_collection_name,
                    **kwargs
                )
                generator_list.append((
                    slashed_collection_name,
                    generator
                ))

        except Exception:
            logger.exception("Error while creating generators")
        finally:
            if self._poller:
                self._poller.close_session()

        logger.info('──── GENERATOR CREATED')
        return generator_list

