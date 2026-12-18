try:
    print("Початок читання файлу")

    file_path = input("Введіть шлях до файлу: ")

    file = open(file_path, "r", encoding="utf-8")
    content = file.read()

except FileNotFoundError as error:
    print(f"Помилка: файл не знайдено: {error}")

except PermissionError as error:
    print(f"Помилка доступу: {error}")

else:
    print("Вміст файлу:")
    print(content)
    file.close()

finally:
    print("Читання файлу завершено")
