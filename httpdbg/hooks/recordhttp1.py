import datetime

from httpdbg.preview import generate_preview
from httpdbg.hooks.record import HTTPRecord
from httpdbg.hooks.record import HTTPRecordReqResp
from httpdbg.hooks.record import HTTPRecordRequest
from httpdbg.hooks.record import HTTPRecordResponse
from httpdbg.utils import chunked_to_bytes
from httpdbg.utils import HTTPDBGHeader


class HTTP1RecordReqResp(HTTPRecordReqResp):
    def __init__(self) -> None:
        super().__init__()
        self._rawdata: bytes = bytes()
        self._rawheaders: bytes = bytes()
        self._headers: list[HTTPDBGHeader] = []

    @property
    def rawheaders(self) -> bytes:
        pass

    @property
    def headers(self) -> list[HTTPDBGHeader]:
        pass

    @property
    def content(self) -> bytes:
        pass

    @property
    def preview(self):
        pass

    @property
    def rawdata(self) -> bytes:
        pass

    @rawdata.setter
    def rawdata(self, value: bytes):
        pass


class HTTP1RecordRequest(HTTPRecordRequest, HTTP1RecordReqResp):
    def __init__(self) -> None:
        super().__init__()
        self._method = bytes()
        self._uri = bytes()
        self._protocol = bytes()

    def _parse_first_line(self) -> None:
        if self.rawheaders:
            firstline = self.rawheaders[: self.rawheaders.find(b"\r\n")]
            self._method, self._uri, self._protocol = firstline.split(b" ")

    @property
    def method(self) -> str:
        if not self._method:
            self._parse_first_line()
        return self._method.decode()

    @property
    def uri(self) -> str:
        pass

    @property
    def protocol(self) -> str:
        pass


class HTTP1RecordResponse(HTTPRecordResponse, HTTP1RecordReqResp):
    def __init__(self):
        super().__init__()
        self._protocol = bytes()
        self._status_code = bytes()
        self._message = bytes()

    def _parse_first_line(self) -> None:
        if self.rawheaders:
            firstline = self.rawheaders[: self.rawheaders.find(b"\r\n")]
            self._protocol, self._status_code, self._message = firstline.split(b" ", 2)

    @property
    def protocol(self) -> str:
        pass

    @property
    def status_code(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass


class HTTP1Record(HTTPRecord):
    def __init__(
        self,
        initiator_id: str,
        group_id: str,
        tag: str = None,
        tbegin: datetime.datetime = None,
        is_client: bool = True,
    ) -> None:
        super().__init__(initiator_id, group_id, tag, tbegin, is_client)
        self.request: HTTP1RecordRequest = HTTP1RecordRequest()
        self.response: HTTP1RecordResponse = HTTP1RecordResponse()

    @property
    def url(self) -> str:
        pass

    @url.setter
    def url(self, value: str) -> None:
        pass

    def receive_data(self, data: bytes):
        if self.is_client:
            self.response.rawdata += data
            if self.response.rawdata.lower() in {
                b"http/1.1 100 continue\r\n\r\n",
                b"http/1.0 100 continue\r\n\r\n",
            }:
                # in case we receive an HTTP 100 code, we do not record it as the final HTTP response headers
                # but we keep the information to display it in the UI
                self.http100 = True
                self.response.rawdata = (
                    bytes()
                )  # very important to have the HTTP request body recorded.
        else:
            self.request.rawdata += data

    def send_data(self, data: bytes):
        if self.is_client:
            self.request.rawdata += data
        else:
            self.response.rawdata += data
