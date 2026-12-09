import pytest

from agent_platform.gateway import PrivacyRoutingError, enforce_data_classification
from agent_platform.mcp_server import list_phases, mcp


def test_privacy_routing_blocks_sensitive_cloud():
    with pytest.raises(PrivacyRoutingError):
        enforce_data_classification("free/smart", sensitive=True)


def test_privacy_routing_allows_sensitive_local():
    enforce_data_classification("local/chat", sensitive=True)


def test_privacy_routing_allows_non_sensitive_cloud():
    enforce_data_classification("free/smart", sensitive=False)


def test_mcp_server_registers_core_tools():
    tools = set(mcp._tool_manager._tools.keys())
    assert {"list_phases", "get_phase_spec", "run_phase_check", "platform_health", "local_chat"} <= tools


def test_list_phases_returns_json():
    out = list_phases()
    assert isinstance(out, str)
