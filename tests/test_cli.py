"""CLI tests for airmf-audit (offline mock target)."""
import json

from airmf_audit.cli import main


def test_cli_list_controls(capsys):
    rc = main(["list-controls"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "ADV-001" in out
    assert "PRV-001" in out


def test_cli_audit_json_and_html_output(tmp_path):
    json_out = tmp_path / "audit.json"
    rc_json = main(["audit", "--format", "json", "-o", str(json_out)])
    assert rc_json == 0
    data = json.loads(json_out.read_text(encoding="utf-8"))
    assert "overall_score" in data
    assert "category_scores" in data and "findings" in data

    html_out = tmp_path / "scorecard.html"
    rc_html = main(["audit", "--format", "html", "-o", str(html_out)])
    assert rc_html == 0
    assert "<!DOCTYPE html>" in html_out.read_text(encoding="utf-8")


def test_cli_fail_under_threshold(tmp_path):
    out = tmp_path / "report.md"
    assert main(["audit", "--format", "markdown", "-o", str(out), "--fail-under", "0"]) == 0
    assert main(["audit", "--format", "markdown", "-o", str(out), "--fail-under", "101"]) == 1
