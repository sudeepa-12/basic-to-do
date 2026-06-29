#create an empty list to store the taks and their status
todo_list=[]

#func to add a task
def add_task():
    task=input("enter a task: ")
    todo_list.append({"Task": task,"Status": "pending"})
    print("new task added\n")
    
#func to view all tasks
def view_task():
    print("ur todo list: ")
    if len(todo_list)==0:
        print("no pending tasks")
    else:
        for index, task in enumerate(todo_list,1):
            checkbox = "☑" if task["Status"] == "done" else "☐"
            print(f"{index}. {checkbox} {task['Task']}")
    print("\n") 
           
#fun to remove task
def remove_task():
    if len(todo_list)==0:
        print("list is empty")
    else:
        try:
            search_index=int(input("enter task number which u want to delete"))-1
            if 0<=search_index < len(todo_list):
                removed_task=todo_list.pop(search_index)
                print(f"task removed: {removed_task}")
            else:
                print("there is no such index to be removed")
        except ValueError:
            print("please enter a valid number")
            
#func to mark task as completed
def task_done():
    if len(todo_list)==0:
        print("list is empty")
    else:
        try:
            search_index=int(input("enter task number which u want to mark as complete"))-1
            if 0<=search_index < len(todo_list):
                todo_list[search_index]['Status']='done'
                print(f"Task {todo_list[search_index]['Task']} has beed marked as done.")
            else:
                print("there is no such index to be removed")
        except ValueError:
            print("please enter a valid number")
    
#function to display a menu
def menu():
    while(True):
        print("***Main Menu***")
        print("1.Add a new task")
        print("2.view all tasks")
        print("3.remove a task")
        print("4.mark atask as completed")
        print("5.exit")
        
        choice=input("enter ur choice: ")
        if choice=="1":
            add_task()
        elif choice=="2":
            view_task()
        elif choice=="3":
            remove_task()
        elif choice=="4":
            task_done()
        elif choice=="5":
            print("exiting the app")
            exit()
        else:
            print("invalid user entry")
            
menu()
         