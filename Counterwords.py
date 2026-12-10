# 1. Создать текстовый файл с несколькими предложениями.
# 2. Открыть файл и прочитать весь текст.
# 3. Вывести прочитанный текст на экран.
# 4. Перевести текст в нижний регистр и разделить его на отдельные слова.
# 5. Удалить знаки препинания.
# 6. Посчитать, сколько раз встречается каждое слово.
# 7. Отсортировать слова по количеству повторений.
# 8. Вывести три самых часто встречающихся слова.
import re
from collections import Counter


def top_words(path, n=3):
    try:
        # Шаг 1. Читаем файл
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()

        print("Содержимое файла:")
        print(text)

        # Шаг 2. Приводим текст к нижнему регистру
        text = text.lower()

        # Шаг 3. Разбиваем текст на слова
        words = re.findall(r"[^\W\d_]+", text)

        print("Список слов:")
        print(words)

        # Шаг 4. Подсчитываем повторения
        word_counts = Counter(words)

        # Шаг 5. Возвращаем самые частые слова
        return word_counts.most_common(n)

    except FileNotFoundError:
        print("Ошибка: файл не найден.")
        return []


# Вызываем функцию
result = top_words("text.txt", 3)

print("Три самых частых слова:")
for word, count in result:
    print(word, "-", count)