"""Тесты примеров из каталога examples."""
import json
from pathlib import Path

import pytest

from converter import convert

EXAMPLES = Path(__file__).parent.parent / "examples"


@pytest.mark.parametrize("name", ["web_server", "greenhouse"])
def test_example(name):
    """Результат примера совпадает с сохранённым JSON."""
    source = (EXAMPLES / f"{name}.conf").read_text(encoding="utf-8")
    expected = (EXAMPLES / f"{name}.json").read_text(encoding="utf-8")
    assert convert(source) == json.loads(expected)
