tasks = []

def add_task(task):
    print("loggin task")
    if not task :
        print("Empty task not allowed")
        return
    tasks.append(task)
    print("Task added:", task)