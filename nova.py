# NOVA - Simple Personal Productivity Assistant
# No third-party packages required. Runs in online Python compilers.

from datetime import datetime

tasks = []
notes = []


def show_help():
    print("""
AVAILABLE COMMANDS

GENERAL
  help                 Show commands
  hello                Greet Nova
  time                 Show current date and time
  exit                 Quit

TASKS
  add task <task>      Add a task
  show tasks           List tasks
  complete task <no>   Mark a task complete
  delete task <no>     Delete a task
  task stats           Show task statistics

NOTES
  note <text>          Save a note
  show notes           List saved notes
  search note <word>   Search notes
  delete note <no>     Delete a note

TOOLS
  calculate <math>     Calculate an expression
  study tips           Show study suggestions
  study plan           Create a simple study plan
  daily plan           Show pending tasks and planning tips
  programming          Show a beginner coding roadmap
""")


def add_task(task_name):
    if not task_name:
        return "Please enter a task description."
    tasks.append({"name": task_name, "completed": False})
    return f"Task added: {task_name}"


def show_tasks():
    if not tasks:
        print("Nova: You have no tasks yet. Add one with 'add task <task>'.")
        return
    print("\n--- YOUR TASKS ---")
    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['name']} [{status}]")


def complete_task(number):
    if number < 1 or number > len(tasks):
        return "That task number doesn't exist."
    if tasks[number - 1]["completed"]:
        return "That task is already completed."
    tasks[number - 1]["completed"] = True
    return f"Completed: {tasks[number - 1]['name']} — well done!"


def delete_task(number):
    if number < 1 or number > len(tasks):
        return "That task number doesn't exist."
    removed = tasks.pop(number - 1)
    return f"Deleted task: {removed['name']}"


def task_stats():
    total = len(tasks)
    completed = sum(task["completed"] for task in tasks)
    pending = total - completed
    percent = (completed / total * 100) if total else 0
    print("\n--- TASK STATISTICS ---")
    print(f"Total: {total} | Completed: {completed} | Pending: {pending}")
    print(f"Completion: {percent:.1f}%")


def add_note(text):
    if not text:
        return "Please enter note text."
    notes.append(text)
    return "Note saved for this session."


def show_notes():
    if not notes:
        print("Nova: No notes saved yet.")
        return
    print("\n--- YOUR NOTES ---")
    for i, note in enumerate(notes, start=1):
        print(f"{i}. {note}")


def search_notes(keyword):
    matches = [(i, note) for i, note in enumerate(notes, start=1)
               if keyword.lower() in note.lower()]
    if not matches:
        print(f"Nova: No notes matched '{keyword}'.")
        return
    print("\n--- SEARCH RESULTS ---")
    for i, note in matches:
        print(f"{i}. {note}")


def delete_note(number):
    if number < 1 or number > len(notes):
        return "That note number doesn't exist."
    removed = notes.pop(number - 1)
    return f"Deleted note: {removed}"


# A restricted calculator: supports numbers and basic arithmetic only.
def calculate(expression):
    import ast
    import operator

    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            if isinstance(node.op, ast.Pow) and abs(evaluate(node.right)) > 10:
                raise ValueError("Exponent is too large.")
            return allowed[type(node.op)](evaluate(node.left), evaluate(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
            return allowed[type(node.op)](evaluate(node.operand))
        raise ValueError("Only basic arithmetic is supported.")

    try:
        result = evaluate(ast.parse(expression, mode="eval").body)
        return f"Result: {result}"
    except ZeroDivisionError:
        return "You cannot divide by zero."
    except Exception:
        return "Please enter a valid arithmetic expression."


def study_tips():
    print("""
--- STUDY TIPS ---
1. Break a large topic into smaller sections.
2. Use active recall instead of only rereading.
3. Practice questions after learning a topic.
4. Take short breaks during study sessions.
5. Review difficult topics regularly.
6. Keep distractions away while studying.
""")


def make_study_plan():
    subject = input("Nova: Which subject are you studying? ").strip()
    if not subject:
        print("Nova: Please enter a subject.")
        return
    try:
        hours = float(input("Nova: How many hours do you have? "))
        if hours <= 0 or hours > 24:
            print("Nova: Enter a realistic number of hours (up to 24).")
            return
    except ValueError:
        print("Nova: Please enter the time as a number.")
        return

    minutes = int(hours * 60)
    session = 40
    full_sessions, remainder = divmod(minutes, session)
    print(f"\n--- STUDY PLAN: {subject} ---")
    for i in range(1, full_sessions + 1):
        print(f"Session {i}: Study for 40 minutes, then take a 10-minute break.")
    if remainder:
        print(f"Final session: Study for {remainder} minutes.")
    print("Tip: Finish with a quick review and practice questions.")


def daily_plan():
    pending = [task["name"] for task in tasks if not task["completed"]]
    print("\n--- DAILY PLAN ---")
    if not pending:
        print("You have no pending tasks. Add tasks or enjoy your free time.")
        return
    print("Your pending tasks:")
    for i, task in enumerate(pending, start=1):
        print(f"{i}. {task}")
    print("\nSuggested order: Start with the most urgent or difficult task.")
    print("Focus on one task at a time and take short breaks.")


def programming_roadmap():
    print("""
--- BEGINNER PROGRAMMING ROADMAP ---
1. Variables and data types
2. Input and output
3. Conditions (if/else)
4. Loops
5. Functions
6. Lists and strings
7. Dictionaries and sets
8. File handling
9. Error handling
10. Build small projects and practice problem-solving
""")


def process_command(command):
    text = command.strip()
    lower = text.lower()

    if lower in ("exit", "quit", "bye"):
        return "Goodbye! Thanks for using Nova. Have a great day!", True

    if lower == "help":
        show_help()
        return "", False

    if lower in ("hello", "hi", "hey", "good morning", "good evening"):
        return "Hello! I'm Nova. What can I help you with today?", False

    if lower in ("time", "date", "today"):
        now = datetime.now()
        return f"Today is {now:%A, %d %B %Y}. The time is {now:%I:%M %p}.", False

    if lower.startswith("add task "):
        return add_task(text[9:].strip()), False

    if lower in ("show tasks", "tasks", "view tasks"):
        show_tasks()
        return "", False

    if lower.startswith("complete task "):
        try:
            return complete_task(int(lower.split()[-1])), False
        except ValueError:
            return "Please enter a valid task number.", False

    if lower.startswith("delete task "):
        try:
            return delete_task(int(lower.split()[-1])), False
        except ValueError:
            return "Please enter a valid task number.", False

    if lower in ("task stats", "task statistics", "statistics"):
        task_stats()
        return "", False

    if lower.startswith("note "):
        return add_note(text[5:].strip()), False

    if lower in ("show notes", "notes", "view notes"):
        show_notes()
        return "", False

    if lower.startswith("search note "):
        keyword = text[12:].strip()
        if not keyword:
            return "Please enter a search word.", False
        search_notes(keyword)
        return "", False

    if lower.startswith("delete note "):
        try:
            return delete_note(int(lower.split()[-1])), False
        except ValueError:
            return "Please enter a valid note number.", False

    if lower.startswith("calculate "):
        return calculate(text[10:].strip()), False

    if lower in ("study tips", "study help", "how to study"):
        study_tips()
        return "", False

    if lower == "study plan":
        make_study_plan()
        return "", False

    if lower in ("daily plan", "plan my day"):
        daily_plan()
        return "", False

    if lower in ("programming", "coding", "programming help"):
        programming_roadmap()
        return "", False

    if "thank" in lower:
        return "You're welcome! Let me know if there's anything else I can help with.", False

    return ("I don't recognize that command yet. Type 'help' to see what I can do.", False)


def main():
    print("=" * 48)
    print("           NOVA - PERSONAL ASSISTANT")
    print("=" * 48)
    print("Welcome! I can help you manage tasks, save notes,")
    print("calculate, plan study sessions, and stay organized.")
    print("Type 'help' for commands or 'exit' to quit.")

    while True:
        try:
            user_input = input("\nYou: ")
            if not user_input.strip():
                print("Nova: Please type a command or question.")
                continue
            response, should_exit = process_command(user_input)
            if response:
                print("Nova:", response)
            if should_exit:
                break
        except KeyboardInterrupt:
            print("\nNova: Session ended. Goodbye!")
            break


if __name__ == "__main__":
    main()
