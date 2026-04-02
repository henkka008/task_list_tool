import sys
import json
import datetime

def add_task():
    task_data = sys.argv[2]
    with open("tasks.json", "r") as f:
        tasks = json.load(f)
    if tasks:
        task_id = max(int(k) for k in tasks.keys()) + 1
    else:
        task_id = 1
    tasks[task_id] = {
        "description" : task_data,
        "status" : "todo",
        "createdAt" : datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "updatedAt" : datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    with open("tasks.json", "w") as f:
        json.dump(tasks, f, indent=2)
    print(f"Task created.")


def delete_task():
    try:
        delete_id = sys.argv[2]
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
        tasks.pop(delete_id)
        with open("tasks.json", "w") as f:
            json.dump(tasks, f, indent=2)
        print(f"Deleted task: {delete_id}")
    except KeyError:
        print("Task does not exists. Please enter a valid task ID.")

def update_task():
    try:
        update_id = sys.argv[2]
        new_description = sys.argv[3]
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
        tasks[update_id]['description'] = new_description
        tasks[update_id]['updatedAt'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("tasks.json", "w") as f:
            json.dump(tasks, f, indent=2)
        print(f"Updated task: {update_id}")
    except KeyError:
        print("Task does not exists. Please enter a valid task ID.")

def list_tasks():
        with open("tasks.json", "r") as f:
            data = json.load(f)
            print("-----Tasks-----")
            print(json.dumps(data, indent=2))

def list_todo_tasks():
    with open("tasks.json", "r") as f:
        data = json.load(f)
        todo_tasks = {}
        for k,v in data.items():
            if v['status'] == "todo":
                todo_tasks[k] = v
        print("-----Tasks-----")
        print(json.dumps(todo_tasks, indent=2))

def list_in_progress_tasks():
    with open("tasks.json", "r") as f:
        data = json.load(f)
        in_progress_tasks = {}
        for k,v in data.items():
            if v['status'] == "in progress":
                in_progress_tasks[k] = v
        print("-----Tasks-----")
        print(json.dumps(in_progress_tasks, indent=2))


def list_done_tasks():
    with open("tasks.json", "r") as f:
        data = json.load(f)
        done_tasks = {}
        for k,v in data.items():
            if v['status'] == "done":
                done_tasks[k] = v
        print("-----Tasks-----")
        print(json.dumps(done_tasks, indent=2))

def check_db():
    try:
        with open("tasks.json", "x") as f:
            f.write("{}")
        print("tasks.json not found... Creating tasks.json")
    except FileExistsError:
        pass

def mark_in_progress():
    try:
        mark_id = sys.argv[2]
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
        if tasks[mark_id]['status'] == "in progress":
            print("This task is already in progress.")
        else:
            tasks[mark_id]['status'] = "in progress"
            tasks[mark_id]['updatedAt'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open("tasks.json", "w") as f:
                json.dump(tasks, f, indent=2)
            print("Marked task in progress.")
    except KeyError:
        print("Task does not exists. Please enter a valid task ID.")

def mark_done():
    try:
        mark_id = sys.argv[2]
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
        if tasks[mark_id]['status'] == "done":
            print("This task is already done.")
        else:
            tasks[mark_id]['status'] = "done"
            tasks[mark_id]['updatedAt'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open("tasks.json", "w") as f:
                json.dump(tasks, f, indent=2)
            print("Marked task done.")
    except KeyError:
        print("Task does not exists. Please enter a valid task ID.")


def main():

    # Check if tasks.json exists. if not create it. needs to be in the same directory as task_list.py
    check_db()

    help_menu = (""
                 "\n-----Help Menu-----\n"
                 "Usage: python3 task_list.py add '<enter task info here>'\n"
                 "Usage: python3 task_list.py list\n"
                 "Usage: python3 task_list.py list todo\n"
                 "Usage: python3 task_list.py list in-progress\n"
                 "Usage: python3 task_list.py list done\n"
                 "Usage: python3 task_list.py delete <id>\n"
                 "Usage: python3 task_list.py update <id> '<enter task info here>'\n"
                 "Usage: python3 task_list.py mark-in-progress <id>\n"
                 "Usage: python3 task_list.py mark-done <id>\n")

    arguments = sys.argv

    #list
    if len(sys.argv) == 2 and sys.argv[1] == "list":
        list_tasks()
    elif len(sys.argv) == 3 and sys.argv[1] == "add":
        add_task()
    elif len(sys.argv) == 3 and sys.argv[1] == "delete":
        delete_task()
    elif len(sys.argv) == 4 and sys.argv[1] == "update":
        update_task()
    elif len(sys.argv)  == 3 and sys.argv[1] == "mark-in-progress":
        mark_in_progress()
    elif len(sys.argv) == 3 and sys.argv[1] == "mark-done":
        mark_done()
    elif len(sys.argv) == 3 and sys.argv[1] == "list" and sys.argv[2] == "todo":
        list_todo_tasks()
    elif len(sys.argv) == 3 and sys.argv[1] == "list" and sys.argv[2] == "in-progress":
        list_in_progress_tasks()
    elif len(sys.argv) == 3 and sys.argv[1] == "list" and sys.argv[2] == "done":
        list_done_tasks()
    else:
        print(help_menu)



if __name__ == "__main__":
    main()