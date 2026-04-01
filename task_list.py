import sys
import json

def add_task():
    pass

def delete_task():
    pass

def update_task():
    pass

def list_tasks():
    pass

def check_db():
    try:
        with open("tasks.json", "x") as f:
            f.write("{}")
        print("tasks.json not found... Creating tasks.json")
    except FileExistsError:
        pass


def main():

    help_menu = (""
                 "\n-----Help Menu-----\n"
                 "Usage: python3 task_list.py add <enter task info here>\n"
                 "Usage: python3 task_list.py list\n"
                 "Usage: python3 task_list.py list todo\n"
                 "Usage: python3 task_list.py list in-progress\n"
                 "Usage: python3 task_list.py list done\n"
                 "Usage: python3 task_list.py delete <id>\n"
                 "Usage: python3 task_list.py update <id> <enter task info here>\n"
                 "Usage: python3 task_list.py mark-in-progress <id>\n"
                 "Usage: python3 task_list.py mark-done <id>\n")

    #Check if tasks.json exists. if not create it. needs to be in the same directory as task_list.py
    check_db()


if __name__ == "__main__":
    main()