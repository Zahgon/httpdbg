from collections.abc import Callable
from contextlib import contextmanager
import functools
from functools import wraps
from typing import Generator


from httpdbg.hooks.utils import getcallargs
from httpdbg.hooks.utils import decorate
from httpdbg.hooks.utils import undecorate
from httpdbg.initiator import httpdbg_endpoint
from httpdbg.records import HTTPRecords


def set_hook_flask_endpoint(records: HTTPRecords, method: Callable):

    pass


def set_hook_flask_add_url_rule(
    records: HTTPRecords,
    method: Callable,
    already_mapped: dict[Callable, Callable],
):

    pass


def set_hook_flask_register_error_handler(
    records: HTTPRecords,
    method: Callable,
    already_mapped: dict[Callable, Callable],
):

    pass


@contextmanager
def hook_flask(records: HTTPRecords) -> Generator[None, None, None]:
    hooks = False
    try:
        import flask

        # we must not apply the hook more than once on a mapped endpoint function
        # AssertionError: View function mapping is overwriting an existing endpoint function: xxxx
        already_mapped: dict[Callable, Callable] = {}

        set_hook_flask_add_url_rule_with_already_mapped = functools.partial(
            set_hook_flask_add_url_rule, already_mapped=already_mapped
        )

        flask.Flask.add_url_rule = decorate(
            records,
            flask.Flask.add_url_rule,
            set_hook_flask_add_url_rule_with_already_mapped,
        )

        set_hook_flask_register_error_handler_with_already_mapped = functools.partial(
            set_hook_flask_register_error_handler, already_mapped=already_mapped
        )

        flask.Flask.register_error_handler = decorate(
            records,
            flask.Flask.register_error_handler,
            set_hook_flask_register_error_handler_with_already_mapped,
        )
        flask.Flask.handle_exception = decorate(
            records, flask.Flask.handle_exception, set_hook_flask_endpoint
        )
        flask.Flask.handle_http_exception = decorate(
            records, flask.Flask.handle_http_exception, set_hook_flask_endpoint
        )
        flask.Flask.handle_user_exception = decorate(
            records, flask.Flask.handle_user_exception, set_hook_flask_endpoint
        )

        hooks = True
    except ImportError:
        pass

    yield

    if hooks:
        flask.Flask.add_url_rule = undecorate(flask.Flask.add_url_rule)
        flask.Flask.register_error_handler = undecorate(
            flask.Flask.register_error_handler
        )
        flask.Flask.handle_exception = undecorate(flask.Flask.handle_exception)
        flask.Flask.handle_http_exception = undecorate(
            flask.Flask.handle_http_exception
        )
        flask.Flask.handle_user_exception = undecorate(
            flask.Flask.handle_user_exception
        )
