from PIL import Image, ImageFilter
from pathlib import Path

path = Path('картинки до')
path2 = Path('картинки после')
path2.mkdir(exist_ok=True)

for file in path.iterdir():

    img = Image.open(file)
    img = img.filter(ImageFilter.EMBOSS) #РЕЛЬЕФ
    new_name = path2/f'{file.stem}_sharp{file.suffix}'
    img.save(new_name)
    print(f"Обработан: {file} → {new_name}")
