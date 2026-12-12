# Valida los datos que ingresan al sistema antes de que sean procesados
# por la lógica del programa.


def validate_title(title):
    if not title or not title.strip():

        return False

    return True


print("Validacion del titulo con o sin espacios")
print(validate_title("Pizza"))
print(validate_title(""))
print(validate_title("   "))
print(validate_title("Supermarket"))
print(validate_title("  Electricity  "))


def validate_amount(amount):

    # Tue si amount es un entero o decimal.
    # False si es otro tipo de dato, como texto.
    if isinstance(amount, (int, float)):

        return amount > 0

    else:
        return False


print("\nValidacion del monton: entero o con decimales")
print(validate_amount(100))
print(validate_amount(25.50))
print(validate_amount(0))
print(validate_amount(-50))
print(validate_amount("hola"))


def validate_transaction_type(transaction_type):

    if transaction_type.lower() == "income" or transaction_type.lower() == "expense":

        return True

    else:
        return False


print("\nValidacion de la trasaccion: entrada o gasto")
print(validate_transaction_type("Income"))
print(validate_transaction_type("INCOME"))
print(validate_transaction_type("income"))
print(validate_transaction_type("Expense"))
print(validate_transaction_type("EXPENSE"))
print(validate_transaction_type("expense"))
print(validate_transaction_type("Test"))
print(validate_transaction_type("TEST"))
