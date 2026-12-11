from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_c75e04():
    raw = [" bravo ", "delta\n", "  ", "cobalt"]
    assert process_data(raw) == ["bravo", "delta", "cobalt"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
