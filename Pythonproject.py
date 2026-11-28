
# Part A — Integer (int)
# four integer variables and print their values and data types

age = 21
number_of_courses = 5
number_of_students = 40
completed_projects = 3

print(age, type(age))
print(number_of_courses, type(number_of_courses))
print(number_of_students, type(number_of_students))
print(completed_projects, type(completed_projects))

# total units sold
monday = 150
tuesday = 180
wednesday = 220

total_units = monday + tuesday + wednesday
print("Total units sold monday+Tuesday+Wednesday:", total_units)

#Remaining products
total_products = 500
sold_products = 175

remaining_products = total_products - sold_products
print("Products left:", remaining_products)

# Part B — Float (float)
# float variables and print their data types

product_price = 250.50
discount = 10.5
average_rating = 4.5
temperature = 32.6

print(product_price, type(product_price))
print(discount, type(discount))
print(average_rating, type(average_rating))
print(temperature, type(temperature))

#Total sales amount
product_price = 250.50
quantity = 4

total_sales = product_price * quantity
print("Total sales:", total_sales)

#percentage from 425 out of 500 marks
marks_obtained = 425
total_marks = 500

percentage = (marks_obtained / total_marks) * 100
print("Percentage:", percentage,"%")    

# Part C — String (str)
# string variables and print their data types
customer_name = "Owais"
city = "Nanded"
product_name = "Laptop"
order_status = "Delivered"

print(customer_name, type(customer_name))
print(city, type(city))
print(product_name, type(product_name))
print(order_status, type(order_status))

#uppercase, lowercase and capitalized text
text = "python data analytics"

print(text.upper())
print(text.lower())
print(text.capitalize())

# Remove extra spaces from a customer name
customer_name = "   Owais Qureshi   "

clean_name = customer_name.strip()
print(clean_name)

# Combine first name and last name 
first_name = "Owais"
last_name = "Qureshi"
full_name = first_name + " " + last_name
print(full_name)

#Part D — Boolean (bool)
#two Boolean variables and print their types
is_customer_active = True
is_order_delivered = False

print(is_customer_active, type(is_customer_active))
print(is_order_delivered, type(is_order_delivered))

## Check if sales amount is greater than 10000
sales_amount = 15000
sales_high = sales_amount > 10000

print(sales_high)


#Check whether a student has passed
marks = 45
is_passed = marks >= 40

print(is_passed)

#Part E — List (list)
#Create a daily sales list and print its type

daily_sales = [100,150, 180, 220]
print(daily_sales, type(daily_sales))

# Access the first, last and third elements
daily_sales = [120,150,180,200,175]
print (daily_sales[0:5:2])

#Add a product using append()
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

products.append("Speaker")
print(products)

#Remove one customer using remove()
customers = ["Aman", "Rahul", "Priya", "Neha", "Arjun"]

customers.remove("Priya")
print(customers)

#Update the second price
prices = [100, 200, 300, 400, 500]

prices[1] = 250
print(prices)

#Use slicing to display the first three monthly sales values
monthly_sales = [12000, 15000, 18000, 20000, 22000, 25000]

print(monthly_sales[0:3])

#Find length, total, maximum, minimum and average
numbers = [10, 20, 30, 40, 50]

print (sum(numbers))
print (max(numbers))
print (min(numbers))
print (len(numbers))

average_number = sum(numbers)/len(numbers)
print (average_number)


#Part F — Tuple (tuple)
# Create a tuple of four quarters.
quartes = ("owais","qureshi","john","alex")
print (quartes)
print (type(quartes))

#Access the first and last elements.
name = ("owais","sahil","jack","veera")
print (name.index("owais"),name.index("veera"))

#Count repeated values using count()
numbers = (10, 20, 30, 10, 40, 50, 10)
print (numbers.count(10))

#Find a category's position using index()
categories = ("Electronics", "Clothing", "Food", "Books")

print(categories.index("Food"))

# Try to change a tuple value
# Numbers = (10, 20, 30, 40, 50)
# Numbers[1] = 25  # This will raise an error because tuples are immutable
# Explanation: A tuple cannot be modified after creation. The assignment statement produces a TypeError

# Part G — Set (set)
# Create a set with duplicate city names.
cities = {"New York", "London", "Paris", "New York", "Tokyo"}
print(cities)
##A set does not allow duplicate elements.
##Python automatically removes the duplicate because a set stores only unique values.

#Add a new product category using add()
categories = {"Electronics", "Clothing", "Food"}

categories.add("Books")
print(categories)

#Remove a customer ID using remove()
customer_ids = {101, 102, 103, 104, 105}

customer_ids.remove(103)
print(customer_ids)

# Find customers common to January and February.
january = {101, 102, 103, 104}
february = {103, 104, 105, 106}

common_customers = january.intersection(february)
print(common_customers)

# Find all unique customers using union()
january = {101, 102, 103, 104}
february = {103, 104, 105, 106}

all_customers = january.union(february)
print(all_customers)

# Find customers present only in January
january = {101, 102, 103, 104}
february = {103, 104, 105, 106}

january_only = january.difference(february)
print(january_only)

# Convert a list with duplicates into a set
list_with_duplicates = [1, 2, 3, 4, 5, 1, 2, 3]
set_without_duplicates = set(list_with_duplicates)
print(set_without_duplicates)

#Part H — Dictionary (dict)
# Create a product dictionary.
product = {
    "product_name": "Laptop",
    "price": 45000,
    "category": "Electronics",
    "stock": 20
}

print(product)
print(type(product))

# Access the product name and price.
print(product["product_name"])
print(product["price"])

# Add a brand key
product["brand"] = "HP"
print(product)

#Update the stock quantity
product["stock"] = 15
print(product)

#Remove one key-value pair using pop()
product.pop("category")
print(product)

#Print keys, values and items
print("Keys:", product.keys())
print("Values:", product.values())
print("Items:", product.items())

#Create a list containing three product dictionaries
products = [
    {"product_name": "Laptop", "price": 45000},
    {"product_name": "Mouse", "price": 500},
    {"product_name": "Keyboard", "price": 1200}
]

print(products[1]["product_name"])
print(products[1]["price"])

# Part I — Conditional Statements
sales = 15000

if sales > 10000:
    print("Sales target condition achieved")
    
#Check whether a student passed or failed
marks = 65

if marks >= 40:
    print("Student passed")
else:
    print("Student failed")

#Check whether the sales target of 50,000 was achieved
sales = 55000
target = 50000

if sales >= target:
    print("Sales target achieved")
else:
    print("Sales target not achieved")
    
#Classify student performance using if-elif-else
marks = 85

if marks >= 80:
    print("Excellent")
elif marks >= 60:
    print("Good")
elif marks >= 40:
    print("Average")
else:
    print("Needs Improvement") #The program checks conditions from top to bottom
    
    
#Check the order status
order_status = "Delivered"
 
if order_status == "Delivered":
    print("Your order has been delivered")
else:
    print("Your order is not delivered yet")
    
    
# Check whether a person is 18 or older
age = 20

if age >= 18:
    print("Person is 18 or older")
else:
    print("Person is under 18")

#Part J — Comparison and Logical Operators
# Check whether the first number is greater than the second
a = 50
b = 30

print(a > b)

# Check whether two numbers are equal using ==
a = 25
b = 25

print(a == b)

# Use and to check two sales conditions
sales = 15000
target = 12000

result = sales > 10000 and target > 10000
print(result)

#Check whether the customer is active and the order is delivered
is_active = True
is_delivered = True

print(is_active and is_delivered)

#Use or to check two sales conditions
sales = 8000
target = 12000

condition1 = sales > 10000
condition2 = target > 10000

print(condition1 or condition2)

#Check whether the customer is active and the order is delivered
is_active = True
is_delivered = True

print(is_active and is_delivered)

#Use or to check two sales conditions
sales = 15000
target = 12000

result = sales > 10000 and target > 10000
print(result)

#Check whether the customer is active and the order is delivered
is_active = True
is_delivered = True

print(is_active and is_delivered)

#Use or to check two sales conditions
sales = 8000
target = 12000

condition1 = sales > 10000
condition2 = target > 10000

print(condition1 or condition2)

#Reverse a Boolean value using not
is_active = True
print(not is_active)

#Part K — Nested if
#Check marks first, then attendance.
marks = 65
attendance = 80

if marks >= 40:
    if attendance >= 75:
        print("Student passed and attendance is sufficient")
    else:
        print("Student passed but attendance is insufficient")
else:
    print("Student failed because of marks")

# Check sales first, then customer type
sales = 15000
customer_type = "Premium"

if sales > 10000:
    if customer_type == "Premium":
        print("High sales from a premium customer")
    else:
        print("High sales from a regular customer")
else:
    print("Sales are not above 10000")

#Part L — Mini Data Analytics Challenges
#Analyze daily sales
daily_sales = [12000, 15000, 18000, 9000, 22000]

print("Total sales:", sum(daily_sales))
print("Highest sales:", max(daily_sales))
print("Lowest sales:", min(daily_sales))
print("Number of records:", len(daily_sales))
print("Average sales:", sum(daily_sales) / len(daily_sales))

#Analyze January and February customers
january = {101, 102, 103, 104}
february = {103, 104, 105, 106}

print("Common customers:", january.intersection(february))
print("All unique customers:", january.union(february))
print("January only:", january.difference(february))

#Create a student dictionary and check pass/fail
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 75,
    "passed": False
}

if student["marks"] >= 40:
    student["passed"] = True
    print(student["name"], "has passed")
else:
    student["passed"] = False
    print(student["name"], "has failed")

print(student)

#Check product price and stock
product = {
    "product_name": "Laptop",
    "price": 45000,
    "stock": 10,
    "category": "Electronics"
}

if product["price"] > 20000:
    print("Product is expensive")
else:
    print("Product is not expensive")

if product["stock"] > 0:
    print("Product is in stock")
else:
    print("Product is out of stock")
    
#Create a complete student performance record using Python data types and conditional statements
student_name = "Owais"
age = 21
marks = 85.0
subjects = ["Python", "Excel", "SQL"]
passed = marks >= 40

quarter_results = (80, 85, 90, 85)
completed_subjects = {"Python", "Excel"}

student_info = {
    "name": student_name,
    "age": age,
    "marks": marks,
    "passed": passed
}

print("Student Name:", student_name)
print("Age:", age)
print("Marks:", marks)
print("Subjects:", subjects)
print("Passed:", passed)
print("Quarter Results:", quarter_results)
print("Completed Subjects:", completed_subjects)
print("Student Information:", student_info)

if marks >= 80:
    print("Performance: Excellent")
elif marks >= 60:
    print("Performance: Good")
elif marks >= 40:
    print("Performance: Average")
else:
    print("Performance: Needs Improvement")
    
#Create a small sales analytics example using at least five Python data types
store_name = "A1 Store"                  # String
total_products = 5                       # Integer
total_sales = 12500.50                   # Float
is_open = True                           # Boolean

product_names = ["Laptop", "Mouse", "Keyboard"]  # List
sales_regions = ("North", "South", "East")       # Tuple
categories = {"Electronics", "Accessories"}      # Set

sales_data = {
    "store": store_name,
    "products": total_products,
    "sales": total_sales,
    "open": is_open
}                                               # Dictionary

print("Store:", store_name)
print("Products:", total_products)
print("Sales:", total_sales)
print("Product names:", product_names)
print("Regions:", sales_regions)
print("Categories:", categories)
print("Sales data:", sales_data)

if total_sales > 10000:
    print("Sales performance is good")
else:
    print("Sales performance needs improvement")
