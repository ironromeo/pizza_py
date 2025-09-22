








def sprositDaNet( vopros ):
    next_order= input(vopros)
    while next_order != "да" and next_order != "нет":
        print ("Мы вас не понимаем. Введите заново.")
        next_order= input(vopros)
    return next_order



def sprositSpisok( vopros, spisok ):
    next_order= input(vopros)
    while next_order not in spisok:
        print ("Мы вас не понимаем. Введите заново.")
        next_order= input(vopros)
    return next_order

# Эта функция красиво оформляет строки(названия товаров с ценой)
def printSpisokPrices(spisok,price_spisok):
    infa = ""
    x = 0
    for item in spisok:
        infa = infa + str(x+1) + ". " + item + " - " + str(price_spisok[x]) + " руб.\n"
        x = x+1
    print (infa)    

# Тут красиво оформляется только название(товаров)
def printSpisok(title, spisok):
    print(title)
    infa = ""
    x = 0
    for item in spisok:
        infa = infa + str(x+1) + ". " + item + "\n"
        x = x+1
    print (infa)    


# Эта функция красиво оформляет строки. И не дает написать меньше одного а также не дает написать больше чем длина списка.
def printSprositSpisok(vopros,spisok,price_spisok):
    print (vopros)
    printSpisokPrices(spisok,price_spisok)
    max_number = len(spisok)
    answer = input(vopros)

    while answer.isnumeric() == False or int(answer) > max_number or int(answer) < 1:
        print ("Мы вас не понимаем. Введите заново. Число от 1 до", max_number)
        answer = input(vopros)
    return int(answer)


#Проверка пароля!,,Е
def chek_parol(name,right_parol):
  
    while True:
        parol = input('Ваш пароль:')
    
        if parol != right_parol:
            print('Неверный пароль')
            continue
        else:
            print('Пароль правильный. Добро пожаловать', name)
            break

        
