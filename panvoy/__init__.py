"""
Usage example:

.. code:: python

   from panvoy import api

   api.parse_jrpn_url()
"""

# Re-export these symbols
# (This promotes them from panvoy.api to panvoy)
from panvoy.api import parse_jrpn_url as parse_jrpn_url

from panvoy.version import version

__all__ = [
    # Modules that every subpackage should see
    'settings',
]

__version__ = version()
