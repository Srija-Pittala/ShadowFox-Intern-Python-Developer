#1. Create a variable named pi and store the value 22/7 in it.
pi=22/7
print("Value of pi:",pi)
print("Data type of pi:", type(pi))

#2. Using reserved keyword as variable
for_=4
print("Variable 'for_' value:", for_)

#3. Simple Interest Calculation
P=int(input("Enter Principal amount:"))
R=int(input("Enter Rate:"))
T=3    #Time
SI=(P * T * R)/100
print("The Simple Interest is:", SI)













#2. Numbers

#FOrmat function example
def format_number(num, fmt):
 return format(num, fmt)
result=format_number(145, 'o')
print("Formatted result (octal):",result)

#2. Pond area and water calculation
r=84
pi=3.14
area=pi*r**2
water_per_m2=1.4
total_water=area*water_per_m2
print("Pond area:", area)
print("Total water (liters):", int(total_water))

#3. Speed calculation
distance=490
time_minutes=7
time_sec=time_minutes*60
speed=distance/time_sec
print("Speed (m/s):",int(speed))












#3. List 


justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print("Initial team:", justice_league)

# 1. Count members
print("Number of members:", len(justice_league))

# 2. Add Batgirl and Nightwing
justice_league.extend(["Batgirl", "Nightwing"])
print("After adding members:", justice_league)

# 3. Make Wonder Woman the leader
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("After making Wonder Woman leader:", justice_league)

# 4. Separate Aquaman and Flash by adding Superman between them
justice_league.remove("Superman")
flash_index = justice_league.index("Flash")
justice_league.insert(flash_index, "Superman")
print("After rearranging:", justice_league)

# 5. Replace with new team
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("New team:", justice_league)

# 6. Sort alphabetically and find new leader
justice_league.sort()
print("Sorted team:", justice_league)
print("New leader:", justice_league[0])






#4.If condition
# 1. BMI Category
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))
BMI = weight / (height ** 2)

if BMI >= 30:
    print("Obesity")
elif BMI >= 25:
    print("Overweight")
elif BMI >= 18.5:
    print("Normal")
else:
    print("Underweight")

# 2. City-country checker
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

city = input("Enter a city name: ")

if city in Australia:
    print(f"{city} is in Australia")
elif city in UAE:
    print(f"{city} is in UAE")
elif city in India:
    print(f"{city} is in India")
else:
    print("City not found.")

# 3. Compare two cities
city1 = input("Enter first city: ")
city2 = input("Enter second city: ")

def find_country(city):
    if city in Australia:
        return "Australia"
    elif city in UAE:
        return "UAE"
    elif city in India:
        return "India"
    else:
        return None

country1 = find_country(city1)
country2 = find_country(city2)

if country1 == country2 and country1:
    print(f"Both cities are in {country1}")
else:
    print("They don't belong to the same country")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
#5. For Loop
    
import random

# 1. Dice simulation
rolls = [random.randint(1, 6) for _ in range(20)]
count_6 = rolls.count(6)
count_1 = rolls.count(1)
count_double_6 = sum(1 for i in range(len(rolls) - 1) if rolls[i] == rolls[i+1] == 6)

print("Dice rolls:", rolls)
print("Number of 6s:", count_6)
print("Number of 1s:", count_1)
print("Two 6s in a row:", count_double_6)

# 2. Jumping jacks routine
total = 0
for i in range(10):
    total += 10
    tired = input("Are you tired? (yes/no): ").lower()
    if tired in ["yes", "y"]:
        skip = input("Do you want to skip remaining sets? (yes/no): ").lower()
        if skip in ["yes", "y"]:
            print(f"You completed a total of {total} jumping jacks.")
            break
    else:
        remaining = 100 - total
        print(f"{remaining} jumping jacks remaining.")
else:
    print("Congratulations! You completed the workout!")












#9.Inheritance
# Base Class
class MobilePhone:
    def __init__(self, screen_type, network_type, dual_sim, front_camera, rear_camera, ram, storage):
        self.screen_type = screen_type
        self.network_type = network_type
        self.dual_sim = dual_sim
        self.front_camera = front_camera
        self.rear_camera = rear_camera
        self.ram = ram
        self.storage = storage

    # Common functionalities
    def make_call(self, number):
        print(f"Calling {number}")

    def receive_call(self, caller):
        print(f"Incoming call from {caller}")

    def take_a_picture(self, camera_type="rear"):
        if camera_type == "front":
            print(f" Taking selfie with {self.front_camera} front camera!")
        else:
            print(f" Taking photo with {self.rear_camera} rear camera!")

    def phone_info(self):
        print(f"""
        Screen Type: {self.screen_type}
        Network Type: {self.network_type}
        Dual SIM: {self.dual_sim}
        Front Camera: {self.front_camera}
        Rear Camera: {self.rear_camera}
        RAM: {self.ram}
        Storage: {self.storage}
        """)


# Child Class 1 - Apple
class Apple(MobilePhone):
    def __init__(self, model, face_id, **kwargs):
        super().__init__(**kwargs) 
        self.model = model
        self.face_id = face_id

    def use_face_id(self):
        if self.face_id:
            print(f"{self.model}: Unlocking using Face ID ")
        else:
            print(f"{self.model}: Face ID not available.")

    def phone_info(self):
        print(f"\n--- Apple {self.model} ---")
        super().phone_info()


# Child Class 2 - Samsung
class Samsung(MobilePhone):
    def __init__(self, model, s_pen, **kwargs):
        super().__init__(**kwargs)
        self.model = model
        self.s_pen = s_pen

    def use_s_pen(self):
        if self.s_pen:
            print(f"{self.model}: Using S-Pen ")
        else:
            print(f"{self.model}: No S-Pen feature available.")

    def phone_info(self):
        print(f"\n--- Samsung {self.model} ---")
        super().phone_info()


# Creating Apple objects
apple1 = Apple(
    model="iPhone 13",
    face_id=True,
    screen_type="Touch Screen",
    network_type="5G",
    dual_sim=False,
    front_camera="12MP",
    rear_camera="48MP",
    ram="4GB",
    storage="128GB"
)

apple2 = Apple(
    model="iPhone SE",
    face_id=False,
    screen_type="Touch Screen",
    network_type="4G",
    dual_sim=False,
    front_camera="8MP",
    rear_camera="12MP",
    ram="3GB",
    storage="64GB"
)

# Creating Samsung objects
samsung1 = Samsung(
    model="Galaxy S21",
    s_pen=False,
    screen_type="Touch Screen",
    network_type="5G",
    dual_sim=True,
    front_camera="16MP",
    rear_camera="48MP",
    ram="8GB",
    storage="256GB"
)

samsung2 = Samsung(
    model="Galaxy Note 20",
    s_pen=True,
    screen_type="Touch Screen",
    network_type="5G",
    dual_sim=True,
    front_camera="12MP",
    rear_camera="64MP",
    ram="12GB",
    storage="512GB"
)

# --- Demonstration ---
apple1.phone_info()
apple1.make_call("9876543210")
apple1.take_a_picture("front")
apple1.use_face_id()

samsung2.phone_info()
samsung2.use_s_pen()
samsung2.take_a_picture()



   









