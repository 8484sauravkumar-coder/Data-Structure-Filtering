
# Data Structure Filtering

# 1. List Filtering
numbers = [10, 25, 30, 45, 50, 65, 70]

even_numbers = [n for n in numbers if n % 2 == 0]

print("Even Numbers:", even_numbers)


# 2. Tuple Filtering
ages = (15, 18, 20, 22, 16, 25)

adults = tuple(age for age in ages if age >= 18)

print("Adult Ages:", adults)


# 3. Dictionary Filtering
students = {
    "Rahul": 85,
    "Aman": 45,
    "Priya": 92,
    "Rohit": 35,
    "Sneha": 78
}

passed_students = {
    name: marks
    for name, marks in students.items()
    if marks >= 50
}

print("Passed Students:", passed_students)


# 4. Set Filtering
values = {5, 10, 15, 20, 25, 30}

filtered_values = {n for n in values if n > 15}

print("Filtered Set:", filtered_values)
