# Step 1 - Product Class
# The Product class represents a specific type of product available in the store (For example, MacBook Air M2). It encapsulates information about the product, including its name and price.
# Additionally, the Product class includes an attribute to keep track of the total quantity of items of that product currently available in the store. When someone will purchase it, the amount will be modified accordingly.
# Class Specification
# Instance variables:
# Name (str)
# Price (float)
# Quantity (int)
# Active (bool)
# Methods
# __init__(self, name, price, quantity)
# Initiator (constructor) method.
# Creates the instance variables (active is set to True).
# If something is invalid (empty name / negative price or quantity), raises an exception.
# ❓ Don’t remember how to raise an exception? Search online or go back to Exceptions lesson in previous Units.
# get_quantity(self) -> int
# Getter function for quantity.
# Returns the quantity (int).
# set_quantity(self, quantity)
# Setter function for quantity. If quantity reaches 0, deactivates the product.
# is_active(self) -> bool
# Getter function for active.
# Returns True if the product is active, otherwise False.
# activate(self)
# Activates the product.
# deactivate(self)
# Deactivates the product.
# show(self) -> str
# Returns a string that represents the product, for example:
# "MacBook Air M2, Price: 1450, Quantity: 100"
# buy(self, quantity) -> float
# Buys a given quantity of the product.
# Returns the total price (float) of the purchase.
# Updates the quantity of the product.
# In case of a problem (when? think about it), raises an Exception.
# Type Hints
# These methods include a sneak peak into type hints. In this case they indicate what type a method is expected to return:
# get_quantity(self) -> int
# We will get back to them in the future - for now, no need to implement them in your code.
# Task
# In the file products.py, create the new class Product according to the specification above.
# When you’re done, you can check that everything works using this code (put it in your main function in the same file):
# bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
# mac = Product("MacBook Air M2", price=1450, quantity=100)
#
# print(bose.buy(50))
# print(mac.buy(100))
# print(mac.is_active())
#
# bose.show()
# mac.show()
#
# bose.set_quantity(1000)
# bose.show()
# Commit reminder
# When you feel like you are finished with step 1 commit your changes with a message akin to “create Product class”. Push your changes to the remote repository.