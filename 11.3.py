import csv
summa = 0
with open('продукты.csv', newline='', encoding='utf8') as fp:
    reader = csv.reader(fp)
    next(fp)
    print('Нужно купить:')
    for s in reader:
        print(f'{s[0]}-{s[1]} шт. за {s[2]} руб')
        summa = summa + int(s[1]) * int(s[2])
    print('Итоговая сумма:', summa )
