import sys
import json
import os

current_directory = os.getcwd()
entries = os.listdir(current_directory)
if "tasks.json" not in entries:
    open("tasks.json", "x")

arguments = sys.argv
script_name = sys.argv[0]



#add
if len(sys.argv) > 1 and sys.argv[1] == "add":
    print(f"Creating new task: {sys.argv[2]}")
    d = {1:sys.argv[2]}
    with open("tasks.json", "w") as f:
        json.loads(f)
    raise Exception("Usage: python3 task_list_old.py add <enter text here>")

#List
elif len(sys.argv) > 1 and sys.argv[1] == "list":
    try:
        with open("task.json","r") as f:
            print(json.load(f))
    except FileNotFoundError:
        print("No tasks.json file found. Use 'add' to add new task.")

else:
    print(""
          "\n-----Help menu-----\n"
          "Usage: python3 task_list_old.py add <enter task name here>\n"
          "Usage: python3 task_list_old.py list\n"
          "Usage: python3 task_list delete <task id>\n"
          "Usage: python3 task_list_old.py update <task id> <enter text here>")