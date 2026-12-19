from __future__ import absolute_import
from dxlclient.message import Request
from dxlbootstrap.util import MessageUtils
from dxlbootstrap.client import Client


class MaxMindGeolocationClient(Client):
    """
    The "MaxMind Geolocation Client" client wrapper class.
    """

    HOST_LOOKUP_TOPIC = "/opendxl-maxmind/service/geolocation/host_lookup"

    #: The host request parameter
    _PARAM_HOST = "host"

    def lookup_host(self, host):
        """
        Looks up Geolocation information for the specified host/IP

        :param host: The host/IP to lookup
        :return: A dictionary (``dict``) containing the details of the Geolocation lookup
        :raises ValueError: If ``host`` is not a non-empty string.
        """
        if not isinstance(host, str) or not host.strip():
            raise ValueError("host must be a non-empty string")

        # Create the DXL request message
        request = Request(self.HOST_LOOKUP_TOPIC)

        # Set the payload on the request message (Python dictionary to JSON payload)
        MessageUtils.dict_to_json_payload(request, {self._PARAM_HOST: host})

        # Perform a synchronous DXL request
        response = self._dxl_sync_request(request)

        # Convert the JSON payload in the DXL response message to a Python dictionary
        # and return it.
        if not response.payload:
            return {}
        payload = MessageUtils.decode_payload(response).rstrip("\0").strip()
        if not payload or payload == "null":
            return {}
        return MessageUtils.json_to_dict(payload) or {}
