text = input("Введите текст:")
words = text.split()

print(f"Количество слов: {len(words)}")
print(f"Количество символов: {len(text)}")

from collections import Counter
most_common = Counter(words).most_common(3)
print("Самые частые слова:", most_common)
