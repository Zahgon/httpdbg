from collections.abc import Callable
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler
import json
from pathlib import Path
import re
from urllib.parse import ParseResult
from urllib.parse import parse_qs
from urllib.parse import urlparse

from httpdbg.log import logger
from httpdbg.webapp.api import RequestListPayload, RequestPayload
from httpdbg.records import HTTPRecords


@contextmanager
def silently_catch_error():
    try:
        yield
    except Exception as ex:
        logger().info(
            f"HttpbgHTTPRequestHandler - silently_catch_error - {str(ex)}",
            exc_info=True,
        )


class HttpbgHTTPRequestHandler(BaseHTTPRequestHandler):

    def __init__(
        self: "HttpbgHTTPRequestHandler", records: HTTPRecords, *args, **kwargs
    ):
        self.records = records
        super().__init__(*args, **kwargs)

    @silently_catch_error()
    def do_GET(self):
        pass

    def serve_static(self, url: ParseResult):

        pass

    def serve_requests(self, url: ParseResult):
        pass

    def serve_request(self, url: ParseResult):
        pass

    def serve_request_content_up(self, url: ParseResult):
        pass

    def serve_request_content_down(self, url: ParseResult):
        pass

    def serve_not_found(self, url: ParseResult):
        pass

    def log_message(self, format, *args):
        pass

    def send_header_no_cache(self):
        pass

    def send_header_with_cache(self, seconds):
        pass
