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


def fileToFile(fname1,fname2): #Создание файла и внесение нужной информации в файл 2
    f1 = open(fname1,"r")
    if os.path.exists(fname2):
        print("Файл с таким именем уже существует, перезаписать?")
        c = input("Напишите 1 если да, 0 если нет.")
        toggle = 0
        while toggle:
            if с == "1":
                f2 = open(fname2,"w")
                f2.close()
                toggle = 0
            elif c == "0":
                f2 = open(fname2,"w")
                f2.close()
                toggle = 0
            else:
                print("Некорректный ввод")
    f1.close()

def fileToFile2(fname1,fname3): #Создание файла и внесение нужной информации в файл 3
    f1 = open(fname1,"r")
    if os.path.exists(fname3):
        print("Файл с таким именем уже существует, перезаписать?")
        c = input("Напишите 1 если да, 0 если нет.")
        toggle = 0
        while toggle:
            if с == "1":
                f3 = open(fname3,"w")
                f3.close()
                toggle = 0
            elif c == "0":
                f3 = open(fname3,"w")
                f3.close()
                toggle = 0
            else:
                print("Некорректный ввод")
    f1.close()


task()
weight = input("Введите границу веса багажа:")
fname1 = input("Введите имя исходного файла: ")
if os.path.exists(fname1):
    fname2 = input("Введите имя результирующего файла 2: ")
    fileToFile(fname1,fname2)
    fname3 = input("Введите имя результирующего файла 3: ")
    fileToFile2(fname1,fname3)
    print("Задание выполнено")
else:
    print("Такого файла не существует")