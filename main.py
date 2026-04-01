import cv2
import time

# Создаем поток ввода с камеры
capture = cv2.VideoCapture(0)
if not capture.isOpened():
    print("Камера не найдена")
    exit()

print("Нажмите ESC для выхода")
print("Отображаются два окна: оригинал (цветное) и преобразованное (ЧБ)")

# Для подсчета кадров
frame_count = 0
start_time = time.time()

while True:
    # Получаем очередной кадр
    ret, frame = capture.read()
    if not ret:
        break

    # ПРЕОБРАЗОВАНИЕ: в черно-белое изображение
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Выводим оба окна
    cv2.imshow("Оригинал (цветное)", frame)  # первое окно - оригинал
    cv2.imshow("Преобразованное (ЧБ)", gray)  # второе окно - черно-белое

    # Ждем 33 мс и проверяем нажатие ESC
    if cv2.waitKey(33) == 27:  # 27 = ESC
        break

    frame_count += 1

# ИЗМЕРЕНИЯ
total_time = time.time() - start_time
fps = frame_count / total_time  # количество кадров в секунду
time_per_frame = (1 / fps) * 1000  # время на один кадр в мс
cpu_load_percent = (time_per_frame / 1000) * 100  # доля времени CPU

print("=" * 60)
print("РЕЗУЛЬТАТЫ ИЗМЕРЕНИЙ:")
print("=" * 60)
print(f"Количество обработанных кадров: {frame_count}")
print(f"Общее время работы программы: {total_time:.2f} сек")
print(f"Среднее количество кадров в секунду (FPS): {fps:.2f}")
print(f"Среднее время обработки одного кадра: {time_per_frame:.2f} мс")
print(f"Доля времени процессора на обработку: {cpu_load_percent:.2f}%")
print("=" * 60)
print("Окна: 1) Оригинал (цветное видео)  2) Преобразованное (черно-белое)")

# Освобождаем ресурсы
capture.release()
cv2.destroyAllWindows()