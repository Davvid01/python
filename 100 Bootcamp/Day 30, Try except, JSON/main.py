#File not found
# with open("a_file.txt") as file:
#     file.read()

#KeyError
# a_dictionary = {"key": "value"}
# value = a_dictionary["key"]
# print(value)
# #value = a_dictionary["non_existent_key"]

# #IndexError
# #fruit_list = ["Apple","Banana","Pear"]
# #fruit = fruit_list[3]

# #TypeError
# text = "abc"
# print(text + 3)

try:
    file = open("a_file.txt") # order is important, if key error were first then except would not generate file
    a_dictionary = {"key":"value"}
    print(a_dictionary["key"])
    
except FileNotFoundError: #dont write bare except beacuse it will capture all types of errors
    file = open("a_file.txt", "w")
    file.write("Something")

except KeyError as error_message:
    print(f"The key {error_message} does not exist")

else: #if no exception were thrown
    content = file.read()
    print(content)

finally:
    raise TypeError("This is an error I that i Made up")

# finally: #no matter what happens
#     file.close()
#     print("File was closed")

height = float(input("Height: "))
weight = float(input("Weight: "))

if height > 3:
    raise ValueError("Human Height should not be over 3 meters.")

bmi = weight / height ** 2
print