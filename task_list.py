import sys
import json

arguments = sys.argv
script_name = sys.argv[0]

#add
if len(sys.argv) > 1 and sys.argv[1] == "add":
    try:
        open("tasks.json", "x")
    except FileExistsError:
        pass

    try:
        print(f"Creating new task: {sys.argv[2]}")
        d = {1:sys.argv[2]}
        with open("tasks.json", "w") as f:
            json.loads(f)
    except:
        print("Usage: python3 task_list.py add <enter text here>")

#List
if len(sys.argv) > 1 and sys.argv[1] == "list":
    try:
        with open("task.json","r") as f:
            print(json.load(f))
    except FileNotFoundError:
        print("No tasks.json file found. Use 'add' to add new task.")

else:
    print(""
          "\n-----Help menu-----\n"
          "Usage: python3 task_list.py add <enter task name here>\n"
          "Usage: python3 task_list.py list\n"
          "Usage: python3 task_list delete <task id>\n"
          "Usage: python3 task_list.py update <task id> <enter text here>")