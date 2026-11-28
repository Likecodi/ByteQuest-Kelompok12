def decimal_to_binary(number):
    if not isinstance(number, int) or isinstance(number, bool) or number < 0:
        raise ValueError("Angka harus berupa integer non-negatif.")

    if number == 0:
        return "0"

    digits = []
    while number > 0:
        remainder = number % 2
        digits.append(str(remainder))
        number = number // 2

    digits.reverse()
    return "".join(digits)

def is_binary_string(value):
    if not isinstance(value, str) or value == "":
        return False
    for character in value:
        if character not in "01":
            return False
    return True

def binary_to_decimal(binary):
    if not is_binary_string(binary):
        raise ValueError("Bilangan biner harus berisi karakter 0 dan 1.")

    value = 0
    for bit in binary:
        value = value * 2 + int(bit)
    return value

def is_decimal_string(value):
    if not isinstance(value, str) or value == "":
        return False
    for character in value:
        if character not in "0123456789":
            return False
    return True
