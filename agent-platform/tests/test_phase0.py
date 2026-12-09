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


def test_gen_code_blocks_protected_grader_paths():
    import sys
    from pathlib import Path

    scripts_dir = str(Path(__file__).resolve().parents[1] / "scripts")
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    from gen_code import safe_write

    with pytest.raises(ValueError, match="protected grader"):
        safe_write("checks/run_check.py", "# tampered", dry_run=True)
    with pytest.raises(ValueError, match="protected grader"):
        safe_write(".github/workflows/ci.yml", "# tampered", dry_run=True)
