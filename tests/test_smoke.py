import importlib

import pytest


@pytest.mark.parametrize("module", ["src.data", "src.analytics", "src.app"])
def test_package_can_be_imported(module):
    assert importlib.import_module(module) is not None
