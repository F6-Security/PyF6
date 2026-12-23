# -*- encoding: utf-8 -*-
"""
Copyright (c) 2025 - present by F6

Base poller: HTTP session, retries, proxies, keys mapping.
"""
import json
import logging
from urllib.parse import urljoin, urlencode
from typing import Union, Optional, Dict, Any

import requests
from requests import Response
from requests.auth import HTTPBasicAuth
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ..const import RequestConsts, TechnicalConsts
from ..exception import ConnectionException, InputException
from ..utils import Validator


logger = logging.getLogger(TechnicalConsts.logger_name)

__all__ = ["Poller"]


class Poller(object):
    """
    Poller is used for requests to any Product.
    """
    def __init__(self, username, api_key, api_url, **kwargs):
        # type: (str, str, Optional[str], Any) -> None
        """
        :param username: Login for the chosen product (Portal).
        :param api_key: API key, generated in your product profile (Portal).
        :param api_url: URL for product API (Portal).
        """
        self._session = requests.Session()
        self.__username = username
        if kwargs.get("auth_type") == 'token':
            self._session.headers.update(RequestConsts.HEADERS)
            self._session.headers.update({"X-API-KEY": api_key})
        else:
            self._session.auth = HTTPBasicAuth(username, api_key)
            self._session.headers.update(RequestConsts.HEADERS)
        self._session.verify = False
        self._session.trust_env = False
        self._api_url = api_url
        self._keys = {}
        self._iocs_keys = {}
        self._mount_adapter_with_retries()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._session.close()

    def _mount_adapter_with_retries(
            self,
            retries=RequestConsts.RETRIES,
            backoff_factor=RequestConsts.BACKOFF_FACTOR,
            status_forcelist=RequestConsts.STATUS_CODE_FORCELIST
    ):
        # type: (int, int, list[int]) -> None
        retry = Retry(
            total=retries,
            read=retries,
            connect=retries,
            backoff_factor=backoff_factor,
            status_forcelist=status_forcelist
        )
        adapter = HTTPAdapter(max_retries=retry)
        self._session.mount('http://', adapter)
        self._session.mount('https://', adapter)

    def _status_code_handler(self, response):
        # type: (Response) -> None
        status_code = response.status_code
        if status_code == 200:
            return
        elif status_code in RequestConsts.STATUS_CODE_MSGS:
            raise ConnectionException(
                f"Status code: {status_code}. Message: {RequestConsts.STATUS_CODE_MSGS[status_code]}"
            )
        else:
            raise ConnectionException(
                f"Something wrong. Status code: {status_code}. Response body: {response.text}."
            )

    def send_request(self, endpoint, params=None, method="GET", decode=True, body=None, **kwargs):
        # type: (str, Optional[dict], str, bool, Optional[dict], Any) -> Any
        """
        Send request based on endpoint and custom params

        :param endpoint: the endpoint will be applied to the existing base URL (api_url) using the urljoin.
        :param params: dict-like object with params that will be set using the urlencode.
        :param method: HTTP method ('GET' or 'POST').
        :param decode: decode output in JSON (True) or leave as plain text (False). By default, set to True.
        :param body: dict-like object that will be sent as JSON in the request body (only for 'POST').
        """

        url = urljoin(self._api_url, endpoint)
        params = urlencode({
            k: int(v) if isinstance(v, bool) else v
            for k, v in (params or {}).items()
            if v is not None and v != "" and v != []
        })
        try:
            if method == "GET":
                response = self._session.get(
                    url,
                    params=params,
                    timeout=RequestConsts.TIMEOUT,
                    proxies=self._session.proxies,
                    **kwargs
                )
            elif method == "POST":
                headers = {"Content-Type": "application/json", "Accept": "application/json"}
                headers.update(kwargs.pop("headers", None) or {})
                response = self._session.post(
                    url,
                    params=params,
                    data=json.dumps(body) if body is not None else None,
                    headers=headers,
                    timeout=RequestConsts.TIMEOUT,
                    proxies=self._session.proxies,
                    **kwargs
                )
            else:
                raise InputException("HTTP method is not allowed")

            response_status_code = response.status_code
            response_headers = response.headers
            response_encoding = response.encoding

            self._status_code_handler(response)
            if decode:
                try:
                    return response.json()
                except requests.exceptions.JSONDecodeError as e:
                    logger.error(
                        f"""
                        An error occurred while decoding the json response to a request to {response.url} \n
                        Response Status Code: {response_status_code} \n
                        Response Headers: {response_headers} \n
                        Detected Encoding: {response_encoding} \n
                        The data obtained in the answer: {response.text} \n
                        """
                    )
                    raise ConnectionException(
                        f"""
                        An error occurred while decoding the json response to a request to {response.url} \n
                        Response Status Code: {response_status_code} \n
                        Response Headers: {response_headers} \n
                        Detected Encoding: {response_encoding} \n
                        The data obtained in the answer: {response.text} \n
                        """
                    )
            return response.content
        except requests.exceptions.Timeout as e:
            raise ConnectionException(f"Max retries reached. Exception message: {e}")

    def set_proxies(self, proxies):
        # type: (dict) -> None
        """
        Sets proxies for `Session` object.

        We'd recommend using the ProxyConfigurator class for proxies.

            Explore the next sample:

                >>> from pyf6_security.utils import ProxyConfigurator
                >>>
                >>> poller = Poller(username='...', api_key='...', api_url='...')
                >>> proxy_dict = ProxyConfigurator.get_proxies(proxy_ip='...', proxy_port='...', proxy_user='...', proxy_pass='...')
                >>> poller.set_proxies(proxy_dict)


        :param proxies: requests-like proxies.
        """
        self._session.proxies = proxies

    def set_verify(self, verify):
        # type: (Union[bool, str]) -> None
        """
        Sets the 'verify' parameter for a `Session` object.

        :param verify: Either a boolean or a path-like. It controls whether we verify
            the server's TLS certificate or a string. In the case of string, it must be a path
            to a CA bundle to use. Defaults to ``True``. When set to
            ``False``, requests will accept any TLS certificate presented by
            the server and will ignore hostname mismatches and/or expired
            certificates, which will make your application vulnerable to
            man-in-the-middle (MitM) attacks. Setting the 'verify' parameter to ``False``
            may be useful during local development or testing.
        """
        self._session.verify = verify

    def set_product(
            self,
            product_type="unknown",
            product_name="unknown",
            product_version="unknown",
            integration_name="unknown",
            integration_version="unknown"
    ):
        # type: (str, str, str, str, str) -> None
        """
        Sets `User-Agent` header to request.

        :param product_type: SIEM, SOAR, TIP, SCRIPT.
        :param product_name: QRadar, Splunk, MaxPatrol, etc.
        :param product_version: Product version.
        :param integration_name: App name of integration.
        :param integration_version: Integration version.
        """
        def _merge(name, version):
            return "{}_{}".format(name, version) if name else "unknown"

        self._session.headers["User-Agent"] = \
            "{product_type}/{product}/{integration}/{username}/{library}".format(
                product_type=product_type,
                product=_merge(product_name, product_version),
                integration=_merge(integration_name, integration_version),
                # default metadata
                username=self.__username,
                library=_merge(TechnicalConsts.library_name, TechnicalConsts.library_version)
            )

    def set_keys(self, collection_name, keys, ignore_validation=False):
        # type: (str, Dict[str, str], Optional[bool]) -> None
        """
        Sets `Keys` to search in the selected collection. It should be python dict where
            key - result name

            value - dot notation string with searchable keys

        Example:
                {"result_name": "searchable_key_1.searchable_key_2"}


        Parser search keys recursively in lists/dicts. If you want to set your own value in the result,
        then start with * before the name. You also can make a full template to nest data in the way you want.

        Explore the next sample:

            Your mapping dict:

                >>> {
                >>>     'network': {'ips': 'iocs.network.ip'},
                >>>     'url': 'iocs.network.url',
                >>>     'type': '*custom_network'
                >>> }

            Received feeds:

                >>> [
                >>>     {
                >>>         'iocs': {
                >>>             'network': [
                >>>                 {
                >>>                     'ip': [1, 2],
                >>>                     'url': 'url.com'
                >>>                 },
                >>>                 {
                >>>                     'ip': [3],
                >>>                     'url': ''
                >>>                 }
                >>>             ]
                >>>         }
                >>>     },
                >>>     {
                >>>         'iocs': {
                >>>             'network': [
                >>>                 {
                >>>                     'ip': [4, 5],
                >>>                     'url': 'new_url.com'
                >>>                 }
                >>>             ]
                >>>         }
                >>>     }
                >>> ]

            Resulted output:

                >>> [
                >>>     {
                >>>         'network': {'ips': [[1, 2], [3]]},
                >>>         'url': ['url.com', ''],
                >>>         'type': 'custom_network'
                >>>     },
                >>>     {
                >>>         'network': {'ips': [[4, 5]]},
                >>>         'url': ['new_url.com'],
                >>>         'type': 'custom_network'
                >>>     }
                >>> ]

        :param collection_name: name of the collection to set mapping keys for.
        :param keys: python dict with mapping keys to parse.
        :param ignore_validation: True or False
        """
        if not ignore_validation:
            Validator.validate_collection_name(collection_name)
            Validator.validate_set_keys_input(keys)
        self._keys[collection_name] = keys

    def set_iocs_keys(self, collection_name, keys, ignore_validation=False):
        # type: (str, Dict[str, str], Optional[bool]) -> None
        """
        Sets keys to search IOCs in the selected collection. `keys` should be the python dict in this format:
        {key_name_you_want_in_result_dict: data_you_want_to_find}. Parser finds keys recursively in lists/dicts,
        so set `data_you_want_to_find` using dot notation: ``firstkey.secondkey``.

        For example:
        Keys {'ips': 'iocs.network.ip', 'url': 'iocs.network.url'} for the list of feeds:

        [
            {
                'iocs': {
                    'network':
                        [{'ip': [1, 2], 'url': 'url.com'}, {'ip': [3], url: ""}]
                }
            },

            {
                'iocs': {
                    'network':
                        [{'ip': [4, 5], 'url': 'new_url.com'}]
                }
            }
        ]

        return this `{'ips': [1, 2, 3, 4, 5], 'url': ['url.com', 'new_url.com']}`.

        :param collection_name: name of the collection whose keys to set.
        :param keys: python dict with keys to get from parse.
        :param ignore_validation: True or False
        """
        if not ignore_validation:
            Validator.validate_collection_name(collection_name)
            Validator.validate_set_iocs_keys_input(keys)
        self._iocs_keys[collection_name] = keys

    def close_session(self):
        """
        Closes the poller session. Use this function to finish the polling process.
        """
        self._session.close()
