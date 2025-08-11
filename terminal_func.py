import time, os
from user_functions 

terminal = "terminal.txt"
curr_user = Food_Journal()

while True:
    if os.path.getsize(terminal) != 0:
        with open(terminal, "r") as file:
            username = file.readline().strip()
            food_option = file.readline().strip()
            if food_option == "C":
                food = file.readline().strip()
                calories = file.readline().strip()
            elif food_option == "R":
                date = file.readline().strip()
            elif food_option == "U":
                food = file.readline().strip()
                calories = file.readline().strip()

    
        if food_option == "C":
            curr_user.first_food_log(username, food, calories)
        elif food_option == "R":
            curr_user.read_food_journal(date, username)
        elif food_option == "U":
            curr_user.update_food_journal(username, food, calories)
    else:
        
        time.sleep(0.25)