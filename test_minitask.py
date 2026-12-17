import pytest
from minitask import add_task, count_tasks, remove_task, search_tasks


@pytest.fixture
def empty_tasks():
    """Provide a fresh empty task list for each test."""
    return []


@pytest.fixture
def sample_tasks():
    """Provide a fresh sample task list for each test."""
    return ["Read", "Practice", "Review"]


@pytest.mark.parametrize(
    "title, expected",
    [
        ("Read chapter 1", "Read chapter 1"),
        ("  Practice  ", "Practice"),
        ("\tSubmit project\n", "Submit project"),
        ("A", "A"),
    ],
)
def test_add_task_normalizes_valid_titles(empty_tasks, title, expected):
    add_task(empty_tasks, title)
    assert empty_tasks == [expected]


@pytest.mark.parametrize("invalid_title", ["", " ", "   ", "\t\n", None, 123])
def test_add_task_rejects_invalid_titles(empty_tasks, invalid_title):
    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(empty_tasks, invalid_title)
    assert empty_tasks == []


@pytest.mark.parametrize(
    "tasks, expected_count",
    [
        ([], 0),
        (["Read"], 1),
        (["Read", "Practice", "Review"], 3),
        (["Read", "Read"], 2),
    ],
)
def test_count_tasks_returns_expected_length(tasks, expected_count):
    assert count_tasks(tasks) == expected_count


def test_count_tasks_with_fixture(sample_tasks):
    assert count_tasks(sample_tasks) == 3


def test_remove_existing_task_returns_true(sample_tasks):
    result = remove_task(sample_tasks, "Read")
    assert result is True
    assert sample_tasks == ["Practice", "Review"]


def test_remove_missing_task_returns_false(sample_tasks):
    result = remove_task(sample_tasks, "Sleep")
    assert result is False
    assert sample_tasks == ["Read", "Practice", "Review"]


@pytest.mark.parametrize(
    "query, expected",
    [
        ("read", ["Read"]),
        ("RE", ["Read", "Review"]),
        ("Practice", ["Practice"]),
        ("missing", []),
    ],
)
def test_search_tasks_matches_case_insensitively(sample_tasks, query, expected):
    assert search_tasks(sample_tasks, query) == expected
