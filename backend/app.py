users = []
def add_user(name):
    users.append(name)
    print("User added:", name)

while True:
    name = input("Enter user name (or 'exit'): ")
    if name == "exit":
        break
    try:
        add_user(name)
#    except:
#        print("Error adding user")
    except Exception as e:
        print("Error:", e)

print("Final users list:", users)
