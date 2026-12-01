from importlib.metadata import version
from importlib.resources import files

import pytest

import hirepilot_ai


@pytest.mark.unit
def test_package_import() -> None:
    assert hirepilot_ai.__name__ == "hirepilot_ai"


@pytest.mark.unit
def test_package_version_available() -> None:
    assert version("hirepilot-ai")


@pytest.mark.unit
def test_typing_marker_exists() -> None:
    assert files("hirepilot_ai").joinpath("py.typed").is_file()
