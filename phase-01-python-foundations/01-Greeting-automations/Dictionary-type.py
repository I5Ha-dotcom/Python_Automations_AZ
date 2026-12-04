from dictionary_users.py import users

APP_NAME = "Hello Automation"
APP_VERSION = "1.0.0"

USERS: dict[str, dict[str, str]] = {
    "alex": {
        "name": "Alex",
        "role": "Administrator",
        "department": "IT Operations",
    },
    "sarah": {
        "name": "Sarah",
        "role": "Developer",
        "department": "Software Engineering",
    },
    "david": {
        "name": "David",
        "role": "IT Support",
        "department": "Technical Support",
    },
}

def display_header() -> None:
    print("="*40)
    print("     PYTHON IT AUTOMATION ENGINEERING")
    print("="*40)

def get_username()-> str:
    return input("\nEnter your username: ").strip().casefold()

def find_user(username : str) -> dict[str , str] | None:
    return USERS.get(username)

def display_welcome_message( username: str , user: dict[str, str] |None, ) -> None: # why this returnes none
    if user is None:
        display_name = username.title() if username else "Guest"
        print(f"\nHello, {display_name}!")
        print("You are not registered in our user dataset.")
        return # why to write return here

    print(f"\nWelcome back, { user['name']}!") # why \n here
    print(f"Role        : {user['role']}")
    print(f"Department  : {user['department']}")
    print(f"Access      :  Registered user") # what happens if typed f and not access  any value
    

def display_application_info() -> None:
    print(f"\nApplication : {APP_NAME}")
    print(f" Version     : {APP_VERSION}")
    print("Status      : Running successfully") # why status


def main() -> None:
    display_header()

    username =get_username()
    user= find_user(username)

    display_welcome_message(username,user)
    display_application_info()

    print( "\n" + "=" * 40 )

if __name__ == "__main__":
   main()



''' output :
1)when in data 
========================================
     PYTHON IT AUTOMATION ENGINEER
========================================

Enter your username: alex

Welcome back, Alex!
Role        : Administrator
Department  : IT Operations
Access      : Registered User

Application : Hello Automation
Version     : 1.0.0
Status      : Running successfully

========================================


2) when not in data
========================================
     PYTHON IT AUTOMATION ENGINEER
========================================

Enter your username: john

Hello, John!
You are not registered in our user dataset.

Application : Hello Automation
Version     : 1.0.0
Status      : Running successfully

========================================
'''
