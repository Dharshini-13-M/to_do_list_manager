class To_do_list:
    def __init__(self):
        self.task=[]
        self.completd=[]
        self.not_completd=[]

    def add(self,t):
        self.task.append(t)

    def view(self):
        for index,ta in enumerate(self.task):
            print(index+1,".",ta)
        
    def completeornot(self):
        for i in self.task:
            print(i,": Task Completed or Not (Yes or No): ")
            t_com=input()
            if t_com=="Yes":
               self.completd.append(i)
            else:
                self.not_completd.append(i)


    def view_completedornot(self):
        print("Completed Task: ")
        for index,ta in enumerate(self.completd):
            print(index+1,".",ta)
        print("\n\nNot Completed Task: ")
        for index_n,ta_n in enumerate(self.not_completd):
            print(index_n+1,".",ta_n) 
        
    
    def delete(self,t_delete):
        for i in self.task:
            if i==t_delete:
                self.task.remove(t_delete)
                print("Deleted successfully")


to=To_do_list()

while True:
    print("\n\n1.Add Task")
    print("2.View Task")
    print("3.Task Completed or Not")
    print("4.View Task Completed or Not")
    print("5.Delete Task")
    print("6.Exit")
    print("------------------------------------------")

    ch=int(input("Enter the Choice: ")) 
    if ch==1:
        t=input("Add the task: ")
        to.add(t)

    elif ch==2:
        to.view()

    elif ch==3:
        to.completeornot()

    elif ch==4:
        to.view_completedornot()

    elif ch==5:
        t_delete=input("Enter the task name to delete: ")
        to.delete(t_delete)

    elif ch==6:
        print("See You Later")
        break

    else:
        print("Invalid Choice.. Pleas select within give option")
