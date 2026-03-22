Name:Chandini Sai Siri
Week2- Data Science Assignment

         TASK-1
 BASIC OPERATIONS
# Step 1: Accept two integer inputs from the user
# input() takes user input as string, so we convert it to integer using int()
num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))
# Step 2: Perform arithmetic operations
# Addition
addition = num1 + num2
# Subtraction
subtraction = num1 - num2
# Multiplication
multiplication = num1 * num2
# Division (checking to avoid division by zero error)
if num2 != 0:
    division = num1 / num2
    modulus = num1 % num2
else:
    division = "Undefined (cannot divide by zero)"
    modulus = "Undefined (cannot divide by zero)"
# Exponentiation (num1 raised to the power of num2)
exponentiation = num1 ** num2
# Step 3: Print results using f-strings (well formatted output)
print("\n===== Arithmetic Operation Results =====")
print(f"First Number: {num1}")
print(f"Second Number: {num2}")
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
print(f"Modulus: {modulus}")
print(f"Exponentiation: {exponentiation}")
print("========================================")

               TASK-2
 WORKING WITH LISTS AND ARRAYS
# Importing NumPy library
import numpy as np
# Step 1: Create a list containing at least 10 numbers
numbers = [12, 45, 7, 23, 56, 89, 34, 67, 2, 90]
# Step 2: Perform required list operations
# Print the length of the list
print("Length of the list:", len(numbers))
# Find maximum value in the list
print("Maximum value:", max(numbers))
# Find minimum value in the list
print("Minimum value:", min(numbers))
# Add a new element to the list
numbers.append(100)
print("List after adding an element:", numbers)
# Remove an element from the list (removing value 7)
numbers.remove(7)
print("List after removing an element:", numbers)
# Sort the list in ascending order
numbers.sort()
print("List sorted in ascending order:", numbers)
# Sort the list in descending order
numbers.sort(reverse=True)
print("List sorted in descending order:", numbers)
# Step 3: Convert the list into a NumPy array
array_numbers = np.array(numbers)
# Calculate Mean
mean_value = np.mean(array_numbers)
# Calculate Median
median_value = np.median(array_numbers)
# Calculate Standard Deviation
std_deviation = np.std(array_numbers)
# Print NumPy calculations
print("\n===== NumPy Calculations =====")
print(f"Mean: {mean_value}")
print(f"Median: {median_value}")
print(f"Standard Deviation: {std_deviation}")
print("================================")

          TASK-3
DICTIONARIES AND SETS

# Step 1: Create a dictionary named 'student'
# Dictionary stores data in key-value pairs
student = {
    "name": "Chandini",
    "age": 20,
    "course": "Data Science",
    "marks": 85
}
# Step 2: Print each key-value pair using a loop
print("Student Details:")
for key, value in student.items():
    print(f"{key} : {value}")
# Step 3: Add a new key called 'grade' with a value
student["grade"] = "A"
print("\nUpdated Student Dictionary (After Adding Grade):")
for key, value in student.items():
    print(f"{key} : {value}")
# Step 4: Create a set of unique courses
# Sets automatically remove duplicate values
courses = {"Python", "Data Science", "AI", "Python"}
print("\nUnique Courses Set:")
print(courses)
# Step 5: Perform set operations
# Creating two sample sets
set1 = {"Python", "AI", "Machine Learning"}
set2 = {"AI", "Data Science", "Deep Learning"}
# Union (all unique elements from both sets)
union_set = set1.union(set2)
# Intersection (common elements in both sets)
intersection_set = set1.intersection(set2)
# Difference (elements in set1 but not in set2)
difference_set = set1.difference(set2)
print("\n===== Set Operations =====")
print(f"Set 1: {set1}")
print(f"Set 2: {set2}")
print(f"Union: {union_set}")
print(f"Intersection: {intersection_set}")
print(f"Difference (Set1 - Set2): {difference_set}")
print("===========================")

       TASK-4
FILE HANDLING

# Step 1: Create student data (simulated as file content)
student_data = """Anita,Python,82
Rahul,Data Science,74
Sneha,AI,91
Kiran,Machine Learning,69
Meera,Python,88
"""
# Step 2: Process the data as if reading from a file
print("Students scoring above 75 marks:\n")
# Split data into lines
lines = student_data.strip().split("\n")
for line in lines:
    # Split each line by comma
    name, course, marks = line.split(",")
    # Convert marks to integer
    marks = int(marks)
    # Check condition
    if marks > 75:
        print(f"Name: {name}, Course: {course}, Marks: {marks}")
