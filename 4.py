def count_vowels(s):
    vowels = "ааа"
    return sum(1 for char in s if char in vowels)

text = input("Введите текст: ")
result = count_vowels(text)
print(f"Количество гласных: {result}")
