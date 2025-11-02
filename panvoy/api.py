"""The primary module in panvoy."""

import base64
import json
from typing import Any
import urllib.parse
import zlib

from .logging import get_logger

JRPN_DOMAIN = 'jrpn.jovial.com'
JRPN_PATH = '/run/index.html'

logger = get_logger(__name__)


def parse_jrpn_url(jrpn_url: str) -> dict[str, Any]:
    """Parses a JRPN state URL into JRPN’s internal state dictionary.

    :param jrpn_url:
        JRPN state URL. Must start with:
        ``https://jrpn.jovial.com/run/index.html``

    :return:
        a dictionary representing JRPN’s internal state
    """
    url = urllib.parse.urlsplit(jrpn_url)

    if not url.netloc == JRPN_DOMAIN:
        raise ValueError(
            f'Domain must be {JRPN_DOMAIN}, got: {url.netloc}'
        )
    if not url.path == JRPN_PATH:
        raise ValueError(
            f'URL path must be {JRPN_PATH}, got: {url.path}'
        )

    logger.debug('url=%s', url)
    query_string = url.query
    query_params_by_name = urllib.parse.parse_qs(query_string)
    if 'state' not in query_params_by_name:
        raise ValueError(
            f'Query string must include `state`, got: {", ".join(query_params_by_name.keys())}'
        )
    state_base64 = query_params_by_name['state'][0]
    state_deflated = base64.urlsafe_b64decode(state_base64)
    state_json = zlib.decompress(state_deflated).decode()
    state = json.loads(state_json)
    assert isinstance(state, dict)
    return state
