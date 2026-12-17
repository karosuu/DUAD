# This module contains the main business logic of the Personal Finance Manager.
# It manages categories and transactions, handles data validation,
# and coordinates the operations between the application's modules.

from models import Category

category_list = []


def add_category():

    name = input("\nIngrese el nombre de la categoria: ")
    color = input("\nIngrese el color de la categoria: ")

    category = Category(name, color)

    category_list.append(category)


add_category()
print()
for category in category_list:
    print(category)
