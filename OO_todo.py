class todo:
    def __init__(self):
        self.todolst = {}

    def task(self):
        n = input("Enter the list name to access\n")
        for k, v in self.todolst.items():
            if n == k:
                while True:
                    print(self.todolst[k])
                    task = input('1.Add task 2.Remove task 3.Search task 4.Quit list\n')
                    if task not in '1234':
                        print("Invalid task")
                    elif task == '1':
                        add = input("Enter the task to add\n")
                        self.todolst[k].append(add)
                        print("You added", add, "to the", n)
                    elif task == '2':
                        if len(v) == 0:
                            print("No tasks to remove!,enter 1 to add")
                        else:
                            rem = input("Enter the task to remove\n")
                            if rem in v:
                                self.todolst[k].remove(add)
                            else:
                                print(rem, "not in", k)
                    elif task == '3':
                        if len(v) == 0:
                            print("No tasks to search!,enter 1 to add")
                        else:
                            search = input("Enter the task to search\n")
                            if search in v:
                                print(search, "exists")
                            else:
                                print("doesn't exist")
                    elif task == '4':
                        print("Quiting the list...")
                        break

    def lists(self):
        while True:
            choice = input('1.create list 2.Delete list 3.Access or Show the list 4.Exit loop \n')
            if choice == "1":
                name = input('Enter the list name:\n')
                self.todolst[name] = []
                print(name, "list is created")
            elif choice == '2':
                if len(self.todolst) == 0:
                    print("No list to del!, enter 1 to add")
                else:
                    d = input("Enter the task to delete")
                    del self.todolst[name]
                    print(d, "deleted successfully")
            elif choice == '3':
                if len(self.todolst) == 0:
                    print("No lists are found!,enter '1' to add list")
                else:
                    for k, v in self.todolst.items():
                        print(k)
                    self.task()
            elif choice == '4':
                for k, v in self.todolst.items():
                    print(k, "=", v)
                break
            else:
                print("Invalid Choice")


a = todo()
a.lists()