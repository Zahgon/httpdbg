from collections.abc import Callable
from contextlib import contextmanager
import functools
from functools import wraps
from typing import Generator

import datetime

from httpdbg.hooks.utils import decorate
from httpdbg.hooks.utils import getcallargs
from httpdbg.hooks.utils import undecorate
from httpdbg.initiator import httpdbg_endpoint
from httpdbg.records import HTTPRecords


# decorate the function decorated by @app.get; @app.post etc.
def set_hook_fastapi_endpoint(records: HTTPRecords, method: Callable):

    pass


def set_hook_fastapi_apirouter_add_api_route(
    records: HTTPRecords,
    method: Callable,
    already_mapped: dict[Callable, Callable],
):

    pass


# decorate the "app" returned by fastapi.routing.get_request_handler to link the socketdata and the endpoint group
def set_hook_fastapi_app(records: HTTPRecords, method: Callable):

    pass


def set_hook_fastapi_routing_get_request_handler(
    records: HTTPRecords, method: Callable
):

    pass


@contextmanager
def hook_fastapi(records: HTTPRecords) -> Generator[None, None, None]:
    hooks = False
    try:
        import fastapi.routing

        already_mapped: dict[Callable, Callable] = {}

        set_hook_fastapi_apirouter_add_api_route_with_already_mapped = (
            functools.partial(
                set_hook_fastapi_apirouter_add_api_route, already_mapped=already_mapped
            )
        )

        fastapi.routing.APIRouter.add_api_route = decorate(
            records,
            fastapi.routing.APIRouter.add_api_route,
            set_hook_fastapi_apirouter_add_api_route_with_already_mapped,
        )

        fastapi.routing.get_request_handler = decorate(
            records,
            fastapi.routing.get_request_handler,
            set_hook_fastapi_routing_get_request_handler,
        )

        hooks = True
    except ImportError:
        pass

    yield

    if hooks:
        fastapi.routing.APIRouter.add_api_route = undecorate(
            fastapi.routing.APIRouter.add_api_route
        )
        fastapi.routing.get_request_handler = undecorate(
            fastapi.routing.get_request_handler
        )
