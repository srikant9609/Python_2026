# Comprehensions in Python-----------------------------------------------------------
# menu =[
#     "mashala chai",
#     "black tea",
#     "green tea",    
#     "ginger tea",
#     "lemon tea",
#     "cardamom tea",
#     "herbal tea",
#     "iced tea",
#     "bubble iced tea"
# ]   

# favorite_tea = ["black tea", "green tea", "iced tea","black tea","green tea"]

# iced_tea_menu = [tea for  tea in menu if "iced" in tea]

# print(iced_tea_menu)

# favorite_iced_tea_unique = {tea for tea in favorite_tea}

# print(favorite_iced_tea_unique)

# recipe_chai ={
#     "mashala chai": ["water", "milk", "sugar", "tea leaves", "spices"],
#     "black tea": ["water", "milk", "sugar", "tea leaves"],
#     "green tea": ["water", "sugar", "green tea leaves"],
#     "ginger tea": ["water", "milk", "sugar", "tea leaves", "ginger"],
#     "lemon tea": ["water", "sugar", "tea leaves", "lemon"],
#     "cardamom tea": ["water", "milk", "sugar", "tea leaves", "cardamom"],
#     "herbal tea": ["water", "herbs", "honey"],
#     "iced tea": ["water", "sugar", "tea leaves", "ice"],
#     "bubble iced tea": ["water", "sugar", "tea leaves", "ice", "tapioca pearls"]
# }

# unique_spices={spices  for ingredients in recipe_chai.values() for spices in ingredients}
# print(unique_spices)

# tea_prices_inr={
#     "mashala chai": 30,
#     "black tea": 25,
#     "green tea": 35,    
#     "ginger tea": 30,
#     "lemon tea": 28,
#     "cardamom tea": 32,
#     "herbal tea": 40,
#     "iced tea": 45,
#     "bubble iced tea": 50
# }

# tea_prices_usd={tea : str(round(price /85, 2)) + " USD" for tea,price in tea_prices_inr.items()}
# print(tea_prices_usd)

# daily_sales=[12,23,445,5666,566,34,23,45,67,89,90,123,456,789,234,567,890]

# high_sales = round(sum(sale for sale in daily_sales)/len(daily_sales))
# print(high_sales)

# Generator and decorator in Python-----------------------------------------------------------



# def mytems():
#     yield "Cup 1: Mashala Chai",
#     yield "Cup 2: Black Tea",
#     yield "Cup 3: Green Tea",   
#     yield "Cup 4: Ginger Tea",
#     yield "Cup 5: Lemon Tea",
#     yield "Cup 6: Cardamom Tea",
#     yield "Cup 7: Herbal Tea",          


# mytems_generator = mytems() 
# for item in mytems_generator:
#     print(item)

# infinite generator

# def infinite_tea():
#     cups = 1
#     while True:
#         yield f"Cup {cups}: Your favorite tea!"
#         cups += 1

# refill = infinite_tea()

# for _ in range(10):
#     print(next(refill))

# Send Generator to yield

# def tea_order():
#     print("Welcome to the Tea Shop!")
#     tea_type = yield 
#     while True:
#         print(f"Served of {tea_type} tea. is ready!")
#         tea_type = yield


# stall= tea_order()
# next(stall)  # Prime the generator  

# stall.send("Green")

# close generator

# def local_tea():
#     yield "Masala Chai",
#     yield "Ginger Tea"

# def imported_tea():
#     yield "Earl Grey",
#     yield "English Breakfast"

# def all_tea():
#     yield from local_tea()
#     yield from imported_tea()  

# all_teagen = all_tea()

# for tea in all_teagen:
#     print(tea)  
# 
# def chai_stall():
#     try: 
#         while True :
#             order= yield "Please select your tea:",
#     except:
#          print("Tea stall is closed. Come back later!")


# tea_shop = chai_stall()
# print(next(tea_shop))
# tea_shop.close()


# decorator in python

# from functools import wraps

# def tea_decorator(func):
#     @wraps(func)
#     def wrapper():
#         print("Preparing your tea...")
#         func()
#         print("Your tea is ready! Enjoy!")
#     return wrapper

# @tea_decorator
# def serve_tea():
#     print("Serving a hot cup of Masala Chai.")


# serve_tea()
# print(serve_tea.__name__)

# def logging_decorator(func):
#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         print(f"Function '{func.__name__}' called with arguments: {args} {kwargs}")
#         result = func(*args, **kwargs)
#         print(f"Function '{func.__name__}' returned: {result}")
#         return result
#     return wrapper

# @logging_decorator
# def add_tea(tea1, tea2):
#     print(f"Adding two teas together. {tea1} and  {tea2}")

# add_tea("Masala Chai", "Ginger Tea") 
# 
# def reqire_admin(func):
#     @wraps(func)
#     def wrapper(userRole):
#         if userRole != "admin":
#             print("Access denied. Admins only.")
#             return
#         return func(userRole) 
#     return wrapper

# @reqire_admin
# def delete_tea_menu(userRole):
#     print("Tea menu deleted successfully.")

# delete_tea_menu("guest")  # Access denied
# delete_tea_menu("admin")  # Tea menu deleted successfully    


# Inheritance and composition in Python-----------------------------------------------------------    
# class BaseChai:
#     def __init__(self,chaitype):
#         self.chaitype= chaitype

#     def prepare(self):
#         print(f"Preparing {self.chaitype} chai base.")

# class MasalaChai(BaseChai):
#     def addingIngredients(self):
#         print("Adding spices: cardamom, cinnamon, ginger, cloves.")

# class ChaiShop:
#     baseChairef= BaseChai
#     def serve(self):
#         base_chairef= self.baseChairef("Masala Chai")
#         base_chairef.prepare()


# class MasalaChaiShop(ChaiShop):
#     chaishop_ref= BaseChai


# shop= ChaiShop()
# shop.serve()

# fan= MasalaChaiShop()
# fan.chaishop_ref.prepare()

# class chaiorder:
#     def __init__(self,sweetness,chaitype,size):
#         self.sweetness= sweetness
#         self.chaitype= chaitype
#         self.size= size

#     @classmethod
#     def from_map(cls,order_map):
#         return cls(
#             sweetness= order_map.get("sweetness","medium"),
#             chaitype= order_map.get("chaitype","masala"),
#             size= order_map.get("size","medium")
#         )
#     @classmethod
#     def from_str(cls,order_str):
#         sweetness, chaitype, size = order_str.split("-")
#         return cls(sweetness, chaitype, size)
    


# order1= chaiorder.from_map({"sweetness":"high","chaitype":"ginger","size":"large"})
# print(order1.__dict__)  

# order2= chaiorder.from_str("low-lemon-small")
# print(order2.__dict__)


# -------------------------
# Engine Class
# -------------------------
# class Engine:
#     def __init__(self, horsepower):
#         self.horsepower = horsepower

#     def get_engine_info(self):
#         return f"{self.horsepower} HP Engine"


# -------------------------
# Vehicle Class
# -------------------------
# class Vehicle:
#     total_vehicles = 0   # Class attribute

#     def __init__(self, brand, model, engine: Engine):
#         self.brand = brand
#         self.model = model
#         self.engine = engine
#         self._rental_price = 0  # backing attribute for property

        # Increment total vehicles
        # Vehicle.total_vehicles += 1

    # Method returning brand, model, engine info
    # def get_details(self):
    #     return f"Brand: {self.brand}, Model: {self.model}, Engine: {self.engine.get_engine_info()}"

    # Static method
    # @staticmethod
    # def get_vehicle_type():
    #     return "Generic Vehicle"

    # Class method
    # @classmethod
    # def get_total_vehicles(cls):
    #     return cls.total_vehicles

    # Property with getter
    # @property
    # def rental_price(self):
    #     return self._rental_price

    # Property setter with validation
    # @rental_price.setter
    # def rental_price(self, value):
    #     if value < 0:
    #         raise ValueError("Rental price cannot be negative.")
    #     self._rental_price = value


# -------------------------
# Car Class (inherits from Vehicle)
# -------------------------
# class Car(Vehicle):
#     def __init__(self, brand, model, engine, seats):
#         super().__init__(brand, model, engine)
#         self.seats = seats

#     # Override get_details()
#     def get_details(self):
#         base_details = super().get_details()
#         return f"{base_details}, Seats: {self.seats}"

# car=Car("Toyota","Camry",Engine(200),5)
# print(car.get_details())  
# 
# 
# def serve_tea(falvor):
#     try:
#        print(f"Serving a hot cup of {falvor} Chai.....") 

#        if falvor == "unknown":
#            raise ValueError("Unknown tea flavor requested.")
#     except Exception as e:
#         print("An error occurred while serving tea:", e) 

#     else:
#         print("Tea served successfully!")
#     finally:
#         print("Thank you for visiting the Tea Shop.")  


# serve_tea("Masala")
# serve_tea("unknown")    
# 
# class InvalidTeaError(Exception): pass    

# def bill(flavour,cups):
#     price_per_cup={
#         "masala":30,
#         "ginger":25,
#         "lemon":20,
#         "green":35
#     }
#     if flavour not in price_per_cup:
#             raise (f"Invalid tea flavor: {flavour}")
#     if not isinstance(cups,int):
#             raise ValueError("Number of cups must be an integer.")  
#     if cups <=0:
#             raise ValueError("Number of cups must be positive.")
#     total_bill= price_per_cup[flavour] * cups
#     print(f"Total bill for {cups} cups of {flavour} tea is: INR {total_bill}")

# # bill("masala",3)
# # bill("herbal","two")    
# bill("lemon",-1)
# # bill("fruit",2)

# name =input("Enter your name: ").strip()
# age =input("Enter your age: ").strip()
# profession =input("Enter your profession: ").strip()
# passion =input("Enter your passion in one line: ").strip()
# emoji =input("Enter your favorite emoji: ").strip()
# website =input("Enter your website URL: ").strip()

# print("\n Select your favorite style")
# print("\n 1. Simple Line")
# print("\n 2. Vertical flair") 
# print("\n 3. Emoji Sandwich")

# print("\n")
# style_choice = input("Enter the style number (1-3): ").strip()

# def generate_bio(style):
#         if style == "1":
#                 return f"{name}, a {age}-year-old {profession}, is passionate about {passion}. Visit: {website} "
#         elif style == "2":
#                 return f"Name: {name}\nAge: {age}\nProfession: {profession}\nPassion: {passion}\nWebsite: {website}"
#         elif style == "3":
#                 return f"{emoji} {name} {emoji}\n{emoji} Age: {age} {emoji}\n{emoji} Profession: {profession} {emoji}\n{emoji} Passion: {passion} {emoji}\n{emoji} Website: {website} {emoji}"
#         else:
#                 return "Invalid style choice. Please select a number between 1 and 3."

# bio =generate_bio(style_choice)
# print(bio)      

# savefilechoice =input("\n Do you want to save this bio to a file? (yes/no)")

# if savefilechoice.lower() == "yes":
#         filename =f"{name.replace(' ','_').lower()}_bio.txt"
#         with open (filename,"w") as file:
#                 file.write(bio)

# print(f" your Bio saved to {filename}")                

# bill spliter

# def getfloatInput(prompt):
#     while True:
#         try:
#             value = float(input(prompt).strip())
#             if value < 0:
#                 print("Please enter a non-negative value.")
#                 continue
#             return value
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")

# print("Welcome to the Bill Splitter!")
# total_people = int(input("Enter the number of people: ").strip())
# names= []
# for i in range(total_people):
#     name = input(f"Enter the name of person {i + 1}: ").strip()
#     names.append(name)

# total_bill = getfloatInput("Enter the total bill amount: ")
# billdistribution=round(total_bill / total_people,2)
# print(f"*" * 10)
# print("\nBill Distribution:")
# for name in names:
#     print(f"{name}: INR {billdistribution}") 

# print(f"*" * 10)     
# 
# emoji_dict={
#     "smile":"😊",
#      "love":"❤️",  
#      "thumbs_up":"👍",
#      "star":"⭐",
#      "fire":"🔥",
#      "coffee":"☕",
#      "tea":"🍵",
#      "cake":"🍰",
#       "party":"🎉",
#        "code":"💻"
# }

# message =input("Enter your message : ").strip()

# for word in message.split():
#     cleaned_word= word.strip(".,!?;:()[]{}\"'").lower()
#     if cleaned_word in emoji_dict:
#         message = message.replace(word,f"{emoji_dict.get(cleaned_word,word)} ")

# print("Emoji-fied Message:")
# print(message)      
#
# import datetime 
# entry =input("What do have learn today ?").strip()
# productivity= input("How productive were you today on a scale of 1-10 ?").strip()

# date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# final_entry = f"{date_str} | Productivity: {productivity}/10 | Entry: {entry}\n"

# final_entry+="\n"+"-"*50 +"\n"
# with open("journal.txt","a",encoding="utf-8") as file:
#     file.write(final_entry)

# import os

# def load_tasks():
#     tasks=[]
#     if os.path.exists("tasks.txt"):
#         with open("tasks.txt","r",encoding="utf-8") as file:
#            for line in file:
#                task,status = line.strip().rsplit(" | ",1)
#                tasks.append({"task":task,"status":status == "done"})
#     return tasks


# def save_tasks(tasks):
#     with open("tasks.txt","w",encoding="utf-8") as file:
#         for task in tasks:
#             status = "done" if task["status"] else "pending"
#             file.write(f"{task['task']} | {status}\n")

# def display_tasks(tasks):
#     if not tasks:
#         print("No tasks found.")
#         return
#     for idx, task in enumerate(tasks,1):
#         status = "✓" if task["status"] else "✗"
#         print(f"{idx}. [{status}] {task['task']}") 


# def task_manager():
#     tasks = load_tasks()
#     while True:
#         print("\nTask Manager")
#         print("1. View Tasks")
#         print("2. Add Task")
#         print("3. Mark Task as Done")
#         print("4. Delete Task")
#         print("5. Exit")

#         choice = input("Enter your choice (1-5): ").strip()

#         if choice == "1" :
#             if not tasks:
#                 print("No tasks available.")
#             display_tasks(tasks)
#         elif choice == "2":
#             task_desc = input("Enter task description: ").strip()
#             tasks.append({"task":task_desc,"status":False})
#             save_tasks(tasks)
#             print("Task added.")
#         elif choice == "3":
#             display_tasks(tasks)
#             task_num = int(input("Enter task number to mark as done: ").strip())
#             if 1 <= task_num <= len(tasks):
#                 tasks[task_num - 1]["status"] = True
#                 save_tasks(tasks)
#                 print("Task marked as done.")
#             else:
#                 print("Invalid task number.")
#         elif choice == "4":
#             display_tasks(tasks)
#             task_num = int(input("Enter task number to delete: ").strip())
#             if 1 <= task_num <= len(tasks):
#                 removed = tasks.pop(task_num - 1)
#                 save_tasks(tasks)
#                 print(f"Task deleted. {removed['task']}")
#             else:
#                 print("Invalid task number.")
#         elif choice == "5":
#             print("Exiting Task Manager. Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please select a number between 1 and 5.")    

# task_manager()  
# 
# import string
# import random
# import getpass

# def check_password_strength(password):
#         issues = []
#         if len(password) < 8:
#             issues.append("Password must be at least 8 characters long.")
#         if not any(char.isupper() for char in password):
#             issues.append("Password must contain at least one uppercase letter.")
#         if not any(char.islower() for char in password):
#             issues.append("Password must contain at least one lowercase letter.")
#         if not any(char.isdigit() for char in password):
#             issues.append("Password must contain at least one digit.")  
#         if not any(char in string.punctuation for char in password):
#             issues.append("Password must contain at least one special character.")

#         return issues 


# def generate_strong_password(length=12):
#       all_characters = string.ascii_letters + string.digits + string.punctuation
#       return ''.join(random.choice(all_characters) for _ in range(length))


# user_password = getpass.getpass("Enter your password: ")
# strength_issues = check_password_strength(user_password)
# if not strength_issues:
#         print("Your password is strong.")
# else:
#         print("Your password is weak due to the following reasons:")
#         for issue in strength_issues:
#             print("-", issue)        

#         generate_choice = input("Do you want to generate a strong password? (yes/no): ").strip().lower()
#         if generate_choice == "yes":
#             strong_password = generate_strong_password()
#             print("Generated strong password:", strong_password)


# print("Welcome to Alarm Clock App")

# while True:
#     seconds= int(input("Set alarm in seconds (or type 'exit' to quit): ").strip())
#     try:
#         if seconds < 1:
#             print("Please enter a greater than 0 seconds.")
#             continue
#         break
#     except ValueError:
#         print("Invalid input please enter a whole number.")

# print(f"Alarm set for {seconds} seconds from now. Relax!")  

# import time

# for remaining in range(seconds,-1,-1):
#     mins,secs= divmod(remaining,60)
#     format_time = f"{mins:02}:{secs:02}"
#     print(f"Time remaining: {format_time}",end="\r")
#     time.sleep(1)

# print("\nAlarm ringing! Wake up!")
# 
# def encript(text,shift):
#     result=""
#     for char in text:
#         if char.isalpha():
#             base=ord('A') if char.isupper() else ord('a')
#             result += chr((ord(char) - base + shift) % 26 + base)
#         else:
#             result += char
#     return result

# def decript(text,shift):
#     return encript(text,-shift)

# function_choice = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()



# if  function_choice == 'e':
#     plain_text = input("Enter the text to encrypt: ").strip()
#     try:
#         shift = int(input("Enter the shift value (1-25): ").strip())
#         if shift < 1 or shift > 25:
#             raise ValueError("Shift value must be between 1 and 25.")
#     except ValueError as e:
#         print("Error:", e)
#         exit()
#     encrypted_text = encript(plain_text,shift)
#     print("Encrypted text:", encrypted_text)
# elif function_choice == 'd':
#     cipher_text = input("Enter the text to decrypt: ").strip()
#     try:
#         shift = int(input("Enter the shift value (1-25): ").strip())
#         if shift < 1 or shift > 25:
#             raise ValueError("Shift value must be between 1 and 25.")
#     except ValueError as e:
#         print("Error:", e)
#         exit()
#     decrypted_text = decript(cipher_text,shift)
#     print("Decrypted text:", decrypted_text)
# else:
#     print("Invalid choice. Please select 'e' or 'd'.")    


# while True:
#      function_choice = input("Type 'e' to encrypt or 'd' or 'quit' to decrypt: ").strip().lower()
#      if function_choice not in ['e','d','quit']:
#          print("Invalid choice. Please select 'e' or 'd or 'quit'.")
#          continue
#      else:
#          if function_choice.lower() == 'e':
#              plain_text = input("Enter the text to encrypt: ").strip()
#              try:
#                  shift = int(input("Enter the shift value (1-25): ").strip())
#                  if shift < 1 or shift > 25:
#                      raise ValueError("Shift value must be between 1 and 25.")
#              except ValueError as e:
#                  print("Error:", e)
#                  continue
#              encrypted_text = encript(plain_text,shift)
#              print("Encrypted text:", encrypted_text)
#          elif function_choice.lower() == 'd':
#              cipher_text = input("Enter the text to decrypt: ").strip()
#              try:
#                  shift = int(input("Enter the shift value (1-25): ").strip())
#                  if shift < 1 or shift > 25:
#                      raise ValueError("Shift value must be between 1 and 25.")
#              except ValueError as e:
#                  print("Error:", e)
#                  continue
#              decrypted_text = decript(cipher_text,shift)
#              print("Decrypted text:", decrypted_text)
#          elif function_choice.lower() == 'quit':
#              print("Exiting the program. Goodbye!")
#              break  

     
