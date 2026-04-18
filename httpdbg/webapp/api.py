from json import JSONEncoder
import traceback
from typing import Any
from typing import Union

from httpdbg.records import HTTPRecords
from httpdbg.records import HTTPRecord


class RequestPayload(JSONEncoder):
    def default(self, req: HTTPRecord) -> dict[str, Any]:
        pass


class RequestListPayload(JSONEncoder):
    def default(self, records: HTTPRecords):
        pass
