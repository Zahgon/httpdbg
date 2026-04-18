import datetime

from httpdbg.preview import generate_preview
from httpdbg.hooks.record import HTTPRecord
from httpdbg.hooks.record import HTTPRecordReqResp
from httpdbg.hooks.record import HTTPRecordRequest
from httpdbg.hooks.record import HTTPRecordResponse
from httpdbg.http_status_code import HTTP_STATUS_CODE_MESSAGE
from httpdbg.utils import HTTPDBGHeader


class HTTP2RecordReqResp(HTTPRecordReqResp):
    def __init__(self) -> None:
        super().__init__()
        self._content: bytes = bytes()
        self._headers: list[HTTPDBGHeader] = list()

    @property
    def content(self) -> bytes:
        pass

    @content.setter
    def content(self, value: bytes):
        pass

    @property
    def headers(self) -> list[HTTPDBGHeader]:
        pass

    @headers.setter
    def headers(self, values: list[tuple[bytes, bytes]]) -> None:
        pass

    @property
    def preview(self):
        pass


class HTTP2RecordRequest(HTTPRecordRequest, HTTP2RecordReqResp):

    @property
    def method(self) -> str:
        return self.get_header(":method")

    @property
    def uri(self) -> str:
        pass

    @property
    def protocol(self) -> str:
        pass


class HTTP2RecordResponse(HTTPRecordResponse, HTTP2RecordReqResp):

    @property
    def protocol(self) -> str:
        pass

    @property
    def status_code(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass


class HTTP2Record(HTTPRecord):
    def __init__(
        self,
        initiator_id: str,
        group_id: str,
        tag: str = None,
        tbegin: datetime.datetime = None,
        is_client: bool = True,
    ) -> None:
        super().__init__(initiator_id, group_id, tag, tbegin, is_client)
        self.request: HTTP2RecordRequest = HTTP2RecordRequest()
        self.response: HTTP2RecordResponse = HTTP2RecordResponse()

    @property
    def url(self) -> str:
        pass

    @url.setter
    def url(self, value: str) -> None:
        pass

    def receive_data(self, data: bytes):
        if self.is_client:
            self.response.content += data
        else:
            self.request.content += data

    def send_data(self, data: bytes):
        if self.is_client:
            self.request.content += data
        else:
            self.response.content += data
