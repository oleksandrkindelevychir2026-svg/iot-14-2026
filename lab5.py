
def log_function_call(func):
    def wrapper(*args, **kwargs):
        print(f"Викликається функція: {func.__name__}")
        result = func(*args, **kwargs)
        print("Функція завершила роботу")
        return result
    return wrapper


class Bug:
    def __init__(self, description, severity, deadline, status, assignee):
        self.description = description
        self.severity = severity
        self.deadline = deadline
        self.status = status
        self.assignee = assignee

    def __str__(self):
        return (f"Bug: {self.description} | "
                f"Severity: {self.severity} | "
                f"Deadline: {self.deadline} | "
                f"Status: {self.status} | "
                f"Assignee: {self.assignee}")


class Backlog:
    def __init__(self):
        self.bugs = []

    def add_bug(self, bug):
        if isinstance(bug, Bug):
            self.bugs.append(bug)
        else:
            print("Помилка: можна додавати тільки об'єкти Bug")

    @log_function_call
    def show_bugs(self):
        for bug in self.bugs:
            print(bug)

    def resolved_bugs(self, developer):
        for bug in self.bugs:
            if bug.assignee == developer and bug.status == "RESOLVED":
                print(bug)

    def sort_by_severity(self):
        priorities = {
            "CRITICAL": 4,
            "HIGH": 3,
            "MEDIUM": 2,
            "LOW": 1
        }

        self.bugs.sort(
            key=lambda bug: priorities[bug.severity],
            reverse=True
        )


if __name__ == "__main__":
    backlog = Backlog()

    bug1 = Bug("Помилка авторизації", "HIGH", "2026-12-01", "RESOLVED", "Andriy")
    bug2 = Bug("Помилка кнопки", "LOW", "2026-12-05", "OPEN", "Ivan")
    bug3 = Bug("Помилка оплати", "CRITICAL", "2026-11-25", "RESOLVED", "Andriy")
    bug4 = Bug("Помилка меню", "MEDIUM", "2026-12-10", "OPEN", "Oleh")

    backlog.add_bug(bug1)
    backlog.add_bug(bug2)
    backlog.add_bug(bug3)
    backlog.add_bug(bug4)

    print("Усі баги:")
    backlog.show_bugs()

    print("\nВирішені баги Andriy:")
    backlog.resolved_bugs("Andriy")

    print("\nБаги після сортування:")
    backlog.sort_by_severity()
    backlog.show_bugs()
