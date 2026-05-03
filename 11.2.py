from PIL import Image
import os

papka = (r'C:\Users\111\Desktop\домик лягушки')

for file in os.listdir(papka):
    if file.endswith(('.jpg', '.png')):
        img = Image.open(os.path.join(papka, file))
        print(f"Размер изображения: {img.size}")
        print(f"Формат: {img.format}")
        print(f"Цветовая модель: {img.mode}")
        img.show()

