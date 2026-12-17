def add_task(tasks, title):
    """Add a validated, trimmed task title to the tasks list."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty")
    tasks.append(title.strip())
    return tasks


def count_tasks(tasks):
    """Return the number of tasks in the list."""
    return len(tasks)


def remove_task(tasks, title):
    """Remove a task title from the list if present; return True if removed, else False."""
    if title not in tasks:
        return False
    tasks.remove(title)
    return True


def search_tasks(tasks, query):
    """Return tasks matching the query string (case-insensitive substring)."""
    normalized_query = query.lower()
    return [task for task in tasks if normalized_query in task.lower()]
