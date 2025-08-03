def add_task(task_text):
    with open("tasks.txt", "a") as file:
        file.write(task_text + "\n")

def get_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []





