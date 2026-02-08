from obsidianlinkbot.markdown import _format_title


def test_simple_title():
    assert _format_title("Hello World") == "Hello-World"


def test_special_characters_removed():
    assert _format_title("What is TCP/IP? A Guide!") == "What-is-TCPIP-A-Guide"


def test_consecutive_spaces_become_single_dash():
    assert _format_title("Hello    World") == "Hello-World"


def test_unicode_characters_removed():
    assert _format_title("Sauliaus Ambrulevičiaus šypsenos") == "Sauliaus-Ambruleviiaus-ypsenos"


def test_leading_trailing_special_chars_stripped():
    assert _format_title("---Hello World---") == "Hello-World"


def test_empty_string():
    assert _format_title("") == ""


def test_only_special_characters():
    assert _format_title("!@#$%^&*()") == ""


def test_truncated_to_100_chars():
    long_title = "a " * 60  # 120 chars worth of content
    result = _format_title(long_title)
    assert len(result) <= 100


def test_numbers_preserved():
    assert _format_title("Top 10 Tips for 2026") == "Top-10-Tips-for-2026"


def test_dashes_in_original_removed():
    assert _format_title("Well-Known Fact") == "WellKnown-Fact"
