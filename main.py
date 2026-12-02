import pandas as p

p.set_option('display.max_columns', None)
p.set_option('display.width', 1000)
data = p.read_csv("data.csv", delimiter=";")
while True:
    ch = input("удалить - 1, изменить - 2, дисперсия - 3, ср. арифметическое - 4, медиана - 5")
    print(data)
    a = input("столбец (чтобы создать новый написать название)")
    if ch == "5":
        med = data[a].median()
        print(med)
    elif ch == "4":
        middle = data[a].mean()
        print(middle)
    elif ch == "3":
        dis = data[a].var()
        print(dis)
    elif ch == "2":
        i = float(input("строка"))
        b = input("на что изменить")
        data.at[i, a] = b
        data.to_csv("data.csv", sep=";", index=False)
    elif ch == "1":
        i = int(input("строка (чтобы создать новый номер следующей строки после последней)"))
        data.at[i, a] = None
        data.to_csv("data.csv", sep=";", index=False)
    else:
        print("это ни 1 ни 2")
    print(data)
