import os as o
def create_todolist():
    n=1
    list={}
    file_n="to do list.txt"
    if o.path.exists(file_n):
        with open(file_n,"r",encoding="utf-8") as file:
            lines=file.readlines()
            last_line=lines[-1].strip()
            try:
                last_key=int(last_line.split("-")[0])
                n=last_key+1
            except(TypeError,ValueError):
                n = len(lines)+1
           
    
    while True:
        user_goal=input(f"{n}.")
        if user_goal.lower()=="done" or user_goal.strip()=="":
           
           break
        list[n]= user_goal
        n+=1
    if o.path.exists(file_n):
        with open(file_n,"a",encoding="utf-8") as file:
             for keys , values in list.items():
                    file.write(f"{keys}-{values}\n")
    else:
    
        with open(file_n, "w",encoding="utf-8") as file:
                    for keys , values in list.items():
                        file.write(f"{keys}-{values}\n")
create_todolist()