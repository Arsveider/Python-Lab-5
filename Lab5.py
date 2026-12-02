def task():
    print("Лабораторная работа №5")
    print("Вариант №4. Выполнил студент группы 6102-020302D Бужлаков А.С.")
    print("Задание:")
    print("В исходном текстовом файле хранится информация о пассажирах: ")
    print("Фамилия пассажира, багаж пассажира: список из 3 вещей и вес каждой вещи.")
    print("В результирующий файл 1 переписать информацию о пассажирах, ")
    print("багаж которых по весу превышает заданный вес.")
    print("Вывести в результирующий файл 2:")
    print("Фамилию пассажира, имеющего багаж максимального веса, и общий вес его багажа,")
    print("а также фамилию пассажира, имеющего багаж минимального веса, и общий вес его багажа")
    print("")

import os.path

def file(fname): #Создание исходного файла
    if os.path.exists(fname):
        print("Файл с таким именем уже существует, перезаписать?")
        toggle = True
        while toggle:
            c = input("Напишите 1 если да, 0 если нет.")
            if c == "1":
                inputFile(fname)
                toggle = False
            elif c == "0":
                toggle = False
            else:
                print("Некорректный ввод")
    else:
        inputFile(fname)

def inputFile (fname): #Внесение строк в файл
    f = open(fname, "w")
    print("Введите фамилию пассажира и его багаж (3 вещи и их вес) через пробел")
    print("Пример:")
    print("Иванов чемодан 15 сумка 5 рюкзак 3")
    lines = []
    finished = False
    nstr = 1
    while not finished:
        s = input(str(nstr)+':').strip()
        if not s:
            finished = True
        else:
            parts = s.split()
            if len(parts) != 7:
                print("Ошибка: нужно 7 элементов — фамилия + 3 пары (вещь вес)")
                valid = False
            else:
                try:
                    w1 = int(parts[2])
                    w2 = int(parts[4])
                    w3 = int(parts[6])
                    if w1 > 0 and w2 > 0 and w3 > 0:
                        valid = True
                    else:
                        print("Ошибка: веса должны быть больше 0")
                        valid = False
                except ValueError:
                    print("Ошибка: веса должны быть целыми числами")
                    valid = False
                var1 = (parts[0].lower().isalpha())
                var2 = (parts[1].lower().isalpha())
                var3 = (parts[3].lower().isalpha())
                var4 = (parts[5].lower().isalpha())
                if not (var1 or var2 or var3 or var4):
                    toggle = False
                    while(toggle == False):
                        print("Фамилия или багаж содержат числа или иные символы, все равно продолжить?")
                        choice = input("Напишите 1 если да, 0 если нет.")
                        if choice == "1":
                            valid = True
                            toggle = True
                        elif choice == "0":
                            valid = False
                            toggle = True
                        else:
                            print("Некорректный ввод")
            if valid:
                lines.append(s)
                nstr+=1

    with open(fname, "w") as f:
        for line in lines:
            f.write(line + "\n")
    f.close()
    return lines

def fileToFile1(fname,fname1, weight): #Создание файла и внесение нужной информации в файл 2
    f = open(fname,"r")
    info = {}
    if os.path.exists(fname1):
        print("Файл с таким именем уже существует, перезаписать?")
        choice = input("Напишите 1 если да, 0 если нет.")
        toggle = True
        while toggle:
            if choice == "1":
                f1 = open(fname1,"w")
                data = f.readlines()
                for s in data:
                    parts = s.split()
                    surname = parts[0]
                    total = 0
                    for i in range(2, 7, 2):
                        iweight = int(parts[i])
                        total += iweight
                    info[surname] = {"info": s.rstrip("\n"), "total": total}
                for surname, d in info.items():
                    if d["total"] > weight:
                        f1.write(d["info"]+ "\n")
                f.close()
                f1.close()
                toggle = False
            elif choice == "0":
                toggle = False
            else:
                print("Некорректный ввод")
    else:
        f1 = open(fname1, "w")
        data = f.readlines()
        for s in data:
            parts = s.split()
            surname = parts[0]
            total = 0
            for i in range(2, 7, 2):
                iweight = int(parts[i])
                total += iweight
            info[surname] = {"info": s.rstrip("\n"), "total": total}
        for surname, d in info.items():
            if d["total"] > weight:
                f1.write(d["info"] + "\n")
        f.close()
        f1.close()

def fileToFile2(fname,fname2): #Создание файла и внесение нужной информации в файл 3
    f = open(fname,"r")
    info={}
    if os.path.exists(fname2):
        print("Файл с таким именем уже существует, перезаписать?")
        choice = input("Напишите 1 если да, 0 если нет.")
        toggle = True
        while toggle:
            if choice == "1":
                f2 = open(fname2,"w")
                data = f.readlines()
                for s in data:
                    parts = s.split()
                    surname = parts[0]
                    total = 0
                    for i in range(2, 7, 2):
                        iweight = int(parts[i])
                        total += iweight
                    info[surname] = total
                maxname = max(info, key=info.get)
                minname = min(info, key=info.get)
                f2.write(maxname + " " + str(info[maxname]) + "\n")
                f2.write(minname + " " + str(info[minname])+ "\n")
                f.close()
                f2.close()
                toggle = False
            elif choice == "0":
                toggle = False
            else:
                print("Некорректный ввод")
    else:
        f2 = open(fname2, "w")
        data = f.readlines()
        for s in data:
            parts = s.split()
            surname = parts[0]
            total = 0
            for i in range(2, 7, 2):
                iweight = int(parts[i])
                total += iweight
            info[surname] = total
        maxname = max(info, key=info.get)
        minname = min(info, key=info.get)
        f2.write(maxname + " " + str(info[maxname]) + "\n")
        f2.write(minname + " " + str(info[minname]) + "\n")
        f.close()
        f2.close()

task()
fname = input("Введите имя исходного файла: ")
file(fname)
toggle = False
while (toggle == False):
    print("Выберите нужное деййствие:")
    print("1. Работа с 1 файлом")
    print("2. Работа со 2 файлом")
    print("3. Заполнить новый исходный файл")
    print("4. Завершение работы")
    choice = input("Введите число (1, 2, 3, 4): ")
    if choice == "1":
        if os.path.exists(fname):
            toggle = True
            while toggle:
                weight = int(input("Введите максимально допустимый вес багажа (целое число): "))
                try:
                    int(weight)
                    if int(weight) < 0:
                        print("Заданный вес не может быть меньше 0")
                    else:
                        fname1 = input("Введите имя результирующего файла 1: ")
                        fileToFile1(fname, fname1, weight)
                        toggle = False
                except ValueError:
                    print("Ошибка: вес должен быть целыми числами")
        else:
            print("Исходного файла не существует")
            print("Для выаолнения действия сначала создайте исходный файл")
    elif choice == "2":
        if os.path.exists(fname):
            fname2 = input("Введите имя результирующего файла 2: ")
            fileToFile2(fname, fname2)
        else:
            print("Исходного файла не существует")
            print("Для выаолнения действия сначала создайте исходный файл")
    elif choice == "3":
        fname = input("Введите имя исходного файла: ")
        file(fname)
    elif choice == "4":
        print("Завершение работы...")
        toggle = True
    else:
        print("Неккоректный ввод")
