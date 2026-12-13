import importlib
import pytest

def test_package_instantiation():
    mod = importlib.import_module("crewai_suprsonic")
    assert mod.CLIENT_NAME.startswith("crewai-suprsonic/")
    tools = mod.get_suprsonic_tools(api_key='omk_test'); assert len(tools) == 11; assert tools[0].name == 'suprsonic_search'

def test_missing_api_key_raises(monkeypatch):
    monkeypatch.delenv("SUPRSONIC_API_KEY", raising=False)
    mod = importlib.import_module("crewai_suprsonic")
    with pytest.raises(ValueError, match="SUPRSONIC_API_KEY"):
        mod._core.resolve_api_key(None)
