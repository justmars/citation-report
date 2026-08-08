import importlib


def test_public_facade_preserves_its_star_import_contract() -> None:
    expected = [
        "publisher",
        "published_report",
        "main",
        "Report",
        "normalize_report_text",
        "REPORT_PATTERN",
        "REPORT_REGEX",
        "ReportOffg",
        "ReportPhil",
        "ReportSCRA",
        "get_publisher_label",
    ]
    module = importlib.import_module("citation_report")
    namespace: dict[str, object] = {}
    exec("from citation_report import *", namespace)

    assert module.__all__ == expected
    assert [name for name in namespace if name != "__builtins__"] == expected
