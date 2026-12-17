# Valida los datos que ingresan al sistema antes de que sean procesados
# por la lógica del programa.
from models import Category
from datetime import datetime


def validate_title(title):
    if not title or not title.strip():

        return False

    return True


def validate_amount(amount):

    # Tue si amount es un entero o decimal.
    # False si es otro tipo de dato, como texto.
    if isinstance(amount, (int, float)):

        return amount > 0

    else:
        return False


def validate_transaction_type(transaction_type):

    if transaction_type.lower() == "income" or transaction_type.lower() == "expense":

        return True

    else:
        return False


def validate_category(category):

    if isinstance(category, Category):

        return True

    else:
        return False


def validate_date(date):
    try:
        date = datetime.strptime(date, "%d/%m/%Y")
    except ValueError:
        return False

    return True

def validate_future_date(date):
    today = datetime.now().date()
    transaction_date = datetime.strptime(date, "%d/%m/%Y").date()
    
    if transaction_date > today:
        return False
    
    else:
        return True

print("Validacion del titulo con o sin espacios")
print(validate_title("Pizza"))
print(validate_title(""))
print(validate_title("   "))
print(validate_title("Supermarket"))
print(validate_title("  Electricity  "))

print("\nValidacion del monton: entero o con decimales")
print(validate_amount(100))
print(validate_amount(25.50))
print(validate_amount(0))
print(validate_amount(-50))
print(validate_amount("hola"))

print("\nValidacion de la transaccion: entrada o gasto")
print(validate_transaction_type("Income"))
print(validate_transaction_type("INCOME"))
print(validate_transaction_type("income"))
print(validate_transaction_type("Expense"))
print(validate_transaction_type("EXPENSE"))
print(validate_transaction_type("expense"))
print(validate_transaction_type("Test"))
print(validate_transaction_type("TEST"))


print("\nValidacion de categoria")
Name: Food
Color: "#FFA500"

category1 = Category("Food", "FFA500")
print(validate_category(category1))
print(validate_category("Food"))

print("\nValidacion de fecha")
print(validate_date("16/12/2026"))
print(validate_date("09/11/1983"))
print(validate_date("31/02/2026"))
print(validate_date("25/13/2026"))
print(validate_date("hola"))
print(validate_date("2026-12-16"))

print("\nValidacion de fecha futura")
print(validate_future_date("15/12/2026"))
print(validate_future_date("16/12/2026"))
print(validate_future_date("17/12/2026"))