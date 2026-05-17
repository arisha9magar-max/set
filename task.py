#   1. Create a dictionary mapping student names to email addresses. Write a
#   program that prompts the user for a name. If the name exists, display the
#   email, otherwise display contact not found.

records = {"gyatso":"gyatso@gmail.com",
           "arisha":"arisha@gmail.com",
           "prashna":"prashna@gmail.com"}

name = input("Enter your name: ").lower()
if name in records:
    print(records[name])

else:
    print("Contact not found")



#  2. Define shopping_list and bought as sets.
#  Compute the set difference to identify unbought items. If items remain, print
#  them if the difference is empty, print Shopping complete

shopping_list = {"Milk", "Bread", "Eggs"}
bought = {"Bread", "Eggs"}

unbought = shopping_list - bought

if unbought:
    print(f"Items remain : {unbought}")

else:
    print("Shopping complete")


#   3. Starting with write a program to add a new_student. 
#   The student should only be added if they are not already in the list. Print a
#   confirmation or an already present message.

class_list = ["ram", "sita", "laxman"]

student = input("Enter your name: ").lower()

if student in class_list:
    print(f"{student} is already present in the class list")

else:
    class_list.append(student)
    print(f"{student} has been added to the class list")


#   4. Given a list of votes.
#   Write a script to count the occurrences of Blue. If the count is 3 or higher,
#   print Blue wins; otherwise, print Blue did not win.

votes = ["Blue", "Red", "Blue", "Green", "Blue"]

blue_count = votes.count("Blue")

if blue_count >= 3:
    print("Blue wins")

else:
    print("Blue did not win")


#   5. Using a dictionary of student grades.  
#   Write a program to check if a specific student's name exists as a key. If found,
#   print their grade; otherwise, indicate that the grade is not available.

grades = {"Ram": 92, "Sita": 88}

result = input("Enter your name: ").capitalize()
if result in grades:
    print(grades[result])

else:
    print("Grade is not available")


#   6. A company accepts an application only if:   
#   The candidate knows Python or Java, and has at least 2 years of experience.
#   Check if at least one skill in applicant[‘skills’] is in required_skills, and
#   experience >= 2. Print priya qualifies or priya does not qualify

applicant = {"name": "Priya", "skills": ["Java","SQL"], "experience_years": 1}
required_skills = {"Python", "Java"}

if (set(applicant["skills"]) & required_skills) and applicant["experience_years"] >= 2:
    print("Priya qualifies")

else:
    print("Priya does not qualify")


#   7. Write a Python program that determines whether an airline passenger’s
#   cabin baggage is allowed based on two rules: The baggage weight must be 7
#   kg or less. The item being carried must not be in banned_items. 
#   Prompt the user to enter the baggage weight and the name of the item. 
#   Convert the item input to lowercase to ensure case-insensitive comparison.
#   If both conditions are satisfied weight <= 7 and item not banned, print Bag
#   allowed. Otherwise, print Bag not allowed.

banned_items = {"scissors", "knife", "lighter"}

baggage = int(input("Enter the weight of your baggage (in kg): "))
item = input("Enter the items carried in your baggage: ").lower().strip()

has_banned_items = any(i in banned_items for i in item)

if baggage <= 7 and not has_banned_items:
    print("Bag allowed")

else:
    print("Bag not allowed")


#   8. Write a program to change shyam salary to 8500 in the following dictionary.

sample_dict = {
    'emp1': {'name': 'Jhon', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Shyam', 'salary': 500}
}

sample_dict['emp3']['salary'] = 8500

print(sample_dict)


#   9. Store two sets of items for Ram and Laxman. Determine if they have zero
#   items in common. Print they picked completely different items or they
#   have some common items based on the result.

ram_items = {"paper", "pen", "pencil"}
laxman_items = {"apple", "banana", "mango"}

common_items = ram_items & laxman_items

if common_items:
    print(f"They have some common items: {common_items}")

else:
    print("They picked completely different items")


#   10. Your task is to write a script that validates an incoming access token and
#   determines the correct network path using three specific checks. The
#   program should follow the exact logic shown in the flowchart.

my_list = [10, 20, 30]
my_tuple = (10, 20, 30)
my_set = {40, 50}
my_dict = {'a': 1, 'b': 2, 'c': 3}

val = 20

if val in my_list and val in my_tuple:
    
    if 'b' in my_dict and val not in my_set:
        print("Path A")

    else:
        print("Path B")
    
else:
    print("Path C")


#   16. Create a dictionary menu where Pizza is 15, Burger is 10, and Salad is 8. 
#   Set order = ‘Pizza’. Write a program that checks if the order exists as a key in
#   the menu. If it does, print the price of that item; if not, print item not found.

menu = {
    'Pizza': 15,
    'Burger': 10,
    'Salad': 8
}

order = input("Enter your order: ").capitalize()

if order in menu:
    print(menu[order])

else:
    print("Item not found")


#   17. Initialize a dictionary. Write a program that checks if the score is greater than 
#   or equal to 80. If it is, add a new key status to the dictionary with the value Pass. 
#   If not, set status to Review. Print the final dictionary.

student_data = {"name": "Sam", "score": 85}

if student_data["score"] >= 80:
    student_data["status"] = "Pass"

else:
    student_data["status"] = "Review"

print(student_data)


#   18. Write a conditional that checks if the input_user exists in the database and
#   if the password matches the value stored for that user. 
#   Print Login Successful or Login Failed.

database = {"admin": "1234", "user": "abcd"}
user_input = 'admin'
user_pass = '1234'

if user_input in database and database[user_input] == user_pass:
    print("Login Successful")    

else:
    print("Login Failed")


#   19. Initialize a list emails and initialize a set blacklisted emails.
#   Set current_email = ‘hari77@test.com’. Write a program that checks if current_email
#   is in all_emails but not in blacklisted. Print "Email Sent" if safe, or 
#   "Blocked" if it fails either condition.

emails = ['ram123@gmail.com', 'hari77@gmail.com']
blacklisted_emails = {'hari77@gmail.com'}

current_email = 'hari77@test.com'

if current_email in emails and current_email not in blacklisted_emails:
    print("Email sent")

else:
    print("Blocked")


#   20. Write a script to check if the target key exists in inventory. If it exists, check
#   if the target is not in restricted_zones and the value in inventory is greater than 0.
#   Print dispatch item if all conditions pass. Print stock error if it fails the inner check, 
#   and invalid zone if it fails the outer check.

inventory = {'A1': 50, 'B2': 0, 'C3': 10}
restricted_zones = {'B2', 'Z9'}
target = 'B2'

if target in inventory:
    if target not in restricted_zones and inventory[target] > 0:
        print("Dispatch item")
    else:
        print("Stock error")
else:
    print("Invalid zone")


#   21. You are developing a student enrollment module. The system must verify course availability and 
#   student eligibility using different Python collection types to ensure data integrity. Write a Python 
#   script that implements an enrollment gatekeeper using the following requirements. Create a set called
#   valid_courses containing python, robotics, java and create a list called hs_grades containing integers 9 through 12. 
#   Capture and Store Data, use input() to collect a student's name, course, and grade as an integer. 
#   Store these three values inside a single Dictionary named student_records. Use if-else statements to 
#   evaluate the data in this exact order: 
#   1. Check if the requested course exists in the valid_courses set. If not, print: {name} selected an invalid course.
#   2. If the course is valid, check if the student's grade is within the hs_grades list. If the grade is less than 9, 
#   print grade too low and if greater than 12, print grade too high.

valid_courses = {'python', 'robotics', 'java'}
hs_grades = [9, 10, 11, 12]

student_name = input("Enter your name: ").capitalize()
course = input("Enter the course you want to study: ").lower()
grade = int(input("Enter the grade you want to study in: "))

student_records = {
    "name": student_name,
    "course": course,
    "grade": grade
}

if course not in valid_courses:
    print(f"{student_name} selected an invalid course.")

else:
    if grade < 9:
        print("Grade too low")

    elif grade > 12:
        print("Grade too high")

    elif course == "robotics" and grade == 9:
        print(f"{student_name} is not eligible for {course}, grade too low")

    else:
        print("Enrollment successful")