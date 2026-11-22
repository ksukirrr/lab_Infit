from datetime import datetime
from PIL import Image, ImageFilter, ImageEnhance

input_path = "Lab2_Media/data/input/"
output_path = "Lab2_media/data/output/"
log_path = "Lab2_Media/logs/history.txt"

while True:
    filename = input("Введите  имя файла для обработки (image1.jpg или image2.png): ").strip()
    if filename:
        break
    print("Имя файла не может быть пустым. Попробуйте снова")

path = input_path + filename

print("Выберите коррекцию:")
print("1 - Свёртка (пространственная фильтрация)")
print("2 - Робастная коррекция")
print("3 - Свёртка + Робастная коррекция")

while True:
    choice = input("Ваш выбор (1, 2 или 3): ").strip()
    if choice in ("1", "2", "3"):
        break
    print("Некорректный ввод. Введите 1, 2 или 3")

if choice == "1":
    filter_name = "Свёртка"
elif choice == "2":
    filter_name = "Робастная коррекция"
else:
    filter_name = "Свёртка + Робастная коррекция"

print(f"Выбрано: {filter_name}")

status = ""
try:
    with Image.open(path) as img:
        img = img.convert("RGB")

        #Свёртка
        if choice in ("1", "3"):
            kernel = ImageFilter.Kernel(
                size = (3,3),
                kernel = (1/9, 1/9, 1/9,
                          1/9, 1/9, 1/9,
                          1/9, 1/9, 1/9),
                scale = 1.0
            )
            img = img.filter(kernel)

        #Робастная корреция
        if choice in ("2", "3"):
            img = img.filter(ImageFilter.MedianFilter(size=3))
            img = ImageEnhance.Contrast(img).enhance(1.5)

        result_path = output_path + "result.jpg"
        img.save(result_path, "JPEG")
        print(f"Готово! Результат сохранён: {result_path}")

        status = "Успешно"

except FileNotFoundError:
    status = "Ошибка: Файл не найден"
    print("Ошибка: файл не найден")

except PermissionError:
    status = "Ошибка доступа"
    print(f"Ошибка: Нет прав на чтение файла {filename}")


with open(log_path, "a", encoding="UTF-8") as log:
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log.write(f"[{time}] Файл: {filename} | Фильтр: {filter_name} | Статус: {status}\n")


    





















    
