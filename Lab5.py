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
def inputFile (fname): #Внесение строк в файл
    f = open(fname, "w")
    print("Введите фамилию пассажира и его багаж (3 вещи и их вес) через пробел")
    print("Пример:")
    print("Иванов чемодан 15 сумка 5 рюкзак 3")
    lines = []
    finished = False
    while not finished:
        s = input("> ").strip()
        if not s:
            finished = True
        else:
            parts = s.split()
            valid = True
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
                    print("Ошибка: веса должны быть числами")
                    valid = False
                var1 = (parts[0] in "qwertyuiopasdfghjklzxcvbnmйцукенгшщзхъфывапролджэячсмитьбю")
                var2 = (parts[1] in "qwertyuiopasdfghjklzxcvbnmйцукенгшщзхъфывапролджэячсмитьбю")
                var3 = (parts[3] in "qwertyuiopasdfghjklzxcvbnmйцукенгшщзхъфывапролджэячсмитьбю")
                var4 = (parts[5] in "qwertyuiopasdfghjklzxcvbnmйцукенгшщзхъфывапролджэячсмитьбю")
                if not (var1 or var2 or var3 or var4):
                    toggle = False
                    while(toggle == False):
                        print("Фамилия или багаж являются числами, все равно продолжить?")
                        c = input("Напишите 1 если да, 0 если нет.")
                        if c == "1":
                            valid = True
                            toggle = True
                        elif c == "0":
                            valid = False
                            toggle = True
                        else:
                            print("Некорректный ввод")
            if valid:
                lines.append(s)

    with open(fname, "w") as f:
        for line in lines:
            f.write(line + "\n")
    f.close()
    return lines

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



def fileToFile1(fname,fname1): #Создание файла и внесение нужной информации в файл 2
    f = open(fname,"r")
    if os.path.exists(fname1):
        print("Файл с таким именем уже существует, перезаписать?")
        c = input("Напишите 1 если да, 0 если нет.")
        toggle = True
        while toggle:
            if c == "1":
                f1 = open(fname1,"w")
                f.close()
                f1.close()
                toggle = False
            elif c == "0":
                toggle = False
            else:
                print("Некорректный ввод")
    else:
        f1 = open(fname1, "w")
        f.close()
        f1.close()

def fileToFile2(fname,fname2): #Создание файла и внесение нужной информации в файл 3
    f = open(fname,"r")
    if os.path.exists(fname2):
        print("Файл с таким именем уже существует, перезаписать?")
        c = input("Напишите 1 если да, 0 если нет.")
        toggle = True
        while toggle:
            if c == "1":
                f2 = open(fname2,"w")
                f.close()
                f2.close()
                toggle = False
            elif c == "0":
                toggle = False
            else:
                print("Некорректный ввод")
    else:
        f2 = open(fname2, "w")
        f.close()
        f2.close()

task()
fname = None
toggle = False
while (toggle == False):
    print("Выберите нужное деййствие:")
    print("1. Заполнить исходный файл")
    print("2. Работа с 1 файлом")
    print("3. Работа со 2 файлом")
    print("4. Завершение работы")
    q = input("Введите число (1, 2, 3, 4): ")
    if q == "1":
        fname = input("Введите имя исходного файла: ")
        file(fname)
    elif q == "2":
        if os.path.exists(fname):
            weight = int(input("Введите максимально допустимый вес багажа (целое число): "))
            fname1 = input("Введите имя результирующего файла 2: ")
            fileToFile1(fname, fname1)
        else:
            print("Исходного файла не существует")
            print("Для выаолнения действия сначала создайте исходный файл")
    elif q == "3":
        if os.path.exists(fname):
            fname2 = input("Введите имя результирующего файла 3: ")
            fileToFile2(fname, fname2)
        else:
            print("Исходного файла не существует")
            print("Для выаолнения действия сначала создайте исходный файл")
    elif q == "4":
        print("Завершение работы...")
        toggle = True
    else:
        print("Неккоректный ввод")
