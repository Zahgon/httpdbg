from collections.abc import Callable
from contextlib import contextmanager
import inspect
import os
import typing
from typing import Generator

from httpdbg.initiator import httpdbg_group
from httpdbg.initiator import httpdbg_tag
from httpdbg.hooks.utils import decorate
from httpdbg.hooks.utils import getcallargs
from httpdbg.hooks.utils import undecorate
from httpdbg.records import HTTPRecords


def set_hook_for_unittest_run(records: HTTPRecords, method: Callable):

    pass


def set_hook_for_unittest_fixture(records: HTTPRecords, method: Callable):

    pass


def set_hook_for_unittest_class_setup(records: HTTPRecords, method: Callable):

    pass


def set_hook_for_unittest_class_teardown(records: HTTPRecords, method: Callable):

    pass


def set_hook_for_unittest_module_setup(records: HTTPRecords, method: Callable):

    pass


def set_hook_for_unittest_module_teardown(records: HTTPRecords, method: Callable):

    pass


@typing.no_type_check
@contextmanager
def hook_unittest(records: HTTPRecords) -> Generator[None, None, None]:
    hooks = False
    try:
        import unittest

        unittest.case.TestCase.run = decorate(
            records, unittest.case.TestCase.run, set_hook_for_unittest_run
        )
        unittest.case.TestCase._callSetUp = decorate(
            records, unittest.case.TestCase._callSetUp, set_hook_for_unittest_fixture
        )
        unittest.case.TestCase._callTearDown = decorate(
            records, unittest.case.TestCase._callTearDown, set_hook_for_unittest_fixture
        )
        unittest.suite.TestSuite._handleClassSetUp = decorate(
            records,
            unittest.suite.TestSuite._handleClassSetUp,
            set_hook_for_unittest_class_setup,
        )
        unittest.suite.TestSuite._tearDownPreviousClass = decorate(
            records,
            unittest.suite.TestSuite._tearDownPreviousClass,
            set_hook_for_unittest_class_teardown,
        )
        unittest.suite.TestSuite._handleModuleFixture = decorate(
            records,
            unittest.suite.TestSuite._handleModuleFixture,
            set_hook_for_unittest_module_setup,
        )
        unittest.suite.TestSuite._handleModuleTearDown = decorate(
            records,
            unittest.suite.TestSuite._handleModuleTearDown,
            set_hook_for_unittest_module_teardown,
        )
        hooks = True
    except ImportError:
        pass

    yield

    if hooks:
        unittest.case.TestCase.run = undecorate(unittest.case.TestCase.run)
        unittest.case.TestCase._callSetUp = undecorate(
            unittest.case.TestCase._callSetUp
        )
        unittest.case.TestCase._callTearDown = undecorate(
            unittest.case.TestCase._callTearDown
        )
        unittest.suite.TestSuite._handleClassSetUp = undecorate(
            unittest.suite.TestSuite._handleClassSetUp
        )
        unittest.suite.TestSuite._tearDownPreviousClass = undecorate(
            unittest.suite.TestSuite._tearDownPreviousClass
        )
        unittest.suite.TestSuite._handleModuleFixture = undecorate(
            unittest.suite.TestSuite._handleModuleFixture
        )
        unittest.suite.TestSuite._handleModuleTearDown = undecorate(
            unittest.suite.TestSuite._handleModuleTearDown
        )
