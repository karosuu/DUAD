# Valida los datos que ingresan al sistema antes de que sean procesados
# por la lógica del programa.


def validate_title(title):
    if not title or not title.strip():
        return False

    return True


print(validate_title("Pizza"))
print(validate_title(""))
print(validate_title("   "))
print(validate_title("Supermarket"))
print(validate_title("  Electricity  "))
