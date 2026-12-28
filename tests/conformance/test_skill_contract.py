"""Cross-agent skill contract checks."""

from huh import skill_text


def test_skill_requests_explanation_without_expanding_authority() -> None:
    text = skill_text()
    assert 'user says "huh", "huh?"' in text
    assert "why" in text and "how" in text
    assert "Preserve prior user constraints and permissions" in text
    assert "Do not expose private reasoning" in text
