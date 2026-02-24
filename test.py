import re
from sl_credentials.snmp import snmph_from_cred_array
from sl_credentials.constants import CRED_SNMP
import logging

logger = logging.getLogger("silo." + __name__)

MY_SNIPPET_NAME = "OSPF Peers"
APPID = self.app_id
SNIPPETID = snippet_id
RESULT = {}
TARGETIP = self.ip

self_ip_oid = '.1.3.6.1.2.1.4.20.1.1.10.1.1.5'
remote_ip_oid = '.1.3.6.1.2.1.14.10.1.1'
peer_state_oid = '.1.3.6.1.2.1.14.10.1.6'
router_id_oid = '.1.3.6.1.2.1.14.10.1.3'
interface_oid = '.1.3.6.1.2.1.31.1.1.1.18'  # New OID for search


def get_router_name(router_id):
    """
    Converts a Router ID to a specific name or returns the original value if no match is found.
    If the value is mapped to a tuple, the tuple is returned so that the first element can be extracted later.
    """
    router_id_str = str(router_id).strip().replace("'", "").replace('"', "")
    logger.debug(f"Comparing cleaned router ID: '{router_id_str}'")