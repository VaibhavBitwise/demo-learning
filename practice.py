# 1. Binary to Decimal Conversion
def binary_to_decimal(binary_str):
    try:
        # Remove spaces and validate
        binary_str = binary_str.replace(' ', '')
        decimal = int(binary_str, 2)
        return decimal
    except ValueError:
        return 'Invalid input: Not a binary number.'

# 2. Caesar Cipher Shifting Technique
def caesar_cipher(text, shift):
    result = ''
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            shifted = (ord(char) - offset + shift) % 26 + offset
            result += chr(shifted)
        else:
            result += char
    return result

# 3. Loop, Condition, String Manipulation
def count_vowels_and_reverse(text):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    if count % 2 == 0:
        return text[::-1], count
    else:
        return text, count

# Interactive Usage:
# 1. Binary to Decimal
binary_input = input("Enter a binary number (e.g., 101101): ")
print("Binary to Decimal:", binary_to_decimal(binary_input))

# 2. Caesar Cipher
text_input = input("Enter text to encrypt (e.g., Hello World!): ")
while True:
    try:
        shift_input = int(input("Enter shift value (e.g., 3): "))
        break
    except ValueError:
        print("Invalid input. Please enter an integer for shift value.")
print("Caesar Cipher:", caesar_cipher(text_input, shift_input))

# 3. Vowel Count and Reverse
string_input = input("Enter a string (e.g., Python Loop Demo): ")
manip_result, vowel_count = count_vowels_and_reverse(string_input)
print("String Manipulation:", manip_result, "| Vowel count:", vowel_count)
   



###nsdansdka
enc = {'a': 1, 'e': 2, 'i': 3, 'o': 4, 'u': 5}

ins = input("Enter a string: ")

l = list(ins)

for idx, ch in enumerate(l):
    for k, v in enc.items():
        if ch.lower() == k:
            l[idx] = str(v)

out = " ".join(l)
print(out)