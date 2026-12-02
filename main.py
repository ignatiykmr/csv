import pandas as p

data = p.read_csv("data.csv", delimiter=";")
while True:
    ch = input("удалить - 1, изменить - 2")
    print(data)
    i = int(input("строка"))
    a = input("столбец")
    b = input("на что изменить")
    if ch == 2:
        data.at[i, a] = b
        data.to_csv("data.csv", sep=";", index=False)
    elif ch == 1:
        data.at[i, a] = ""
        data.to_csv("data.csv", sep=";", index=False)
    else:
        print("это ни 1 ни 2")