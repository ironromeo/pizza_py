



import drawpizza
import esen_utils as u
import turtle


names = ['Есения','Рома','Катенька','Максик','Тая','Дедушка']
parols = ['2013202','505658','1986','фываолдж','2011','2027']
skidkas = ['40%','35','99','100','45','15']




print(':) :) :) :)')
print(':) :) :)')
print(':) :)')
print(':)')
print('Привет! 🖐 Введите логин и пароль.')
while True:
    login = input('Ваш логин:')

    login_found = False
    found_number = -1
    count = (len( names))
    
    for number in range(count):
        name = names[number]
        if login == name:
            login_found = True
            found_number = number
            print('Добро пожаловать', name)
            break
    if login_found == False:
        reg_ = u.sprositDaNet('Ваш логин не найден. Хотите зарегистрироватся как?' +login)
        if reg_ == 'нет':
            continue
        
        elif reg_ == 'да':
            while True:
                new_parol= input('Какой будет ваш пароль?: ')
                restart_parol=input('Повторите пароль: ')
                if restart_parol != new_parol:
                    print('Неверный повтор пароля. Введите пожалуйста заново.')
                else:
                    print('Регистрация прошла успешно! Спасибо!!!')
                    break
            names.append(login)
            parols.append(new_parol)
            skidkas.append('0')


            


    else:
        break

#Проверка пароля!,,Е
right_parol = parols[found_number]
u.chek_parol(name,right_parol)


 
skidki = skidkas[found_number]



pizza_1 = {}
pizza_1['Название'] = 'Пепперони'
pizza_1['На складе'] = 10
pizza_1['Состав'] = 'Состав пепперони: томатная паста, сыр пармезан, колбаса пеперони, тесто дрожжевое'
pizza_1['Цена'] = 999


pizza_2 = {}
pizza_2['Название'] = 'Сырная'
pizza_2['На складе'] = 20
pizza_2['Состав'] = 'Состав сырной пиццы: томатная паста, сыр моцарелла, тесто дрожжевое'
pizza_2['Цена'] = 474


pizza_3 = {}
pizza_3['Название'] = 'Капричиоза'
pizza_3['На складе'] = 15
pizza_3['Состав'] = 'Состав пиццы капричиозы: томатная паста, сыр пармезан, помидоры черри, грибы шампиньоны, тесто дрожжевое'
pizza_3['Цена'] = 888


pizza_4 = {}
pizza_4['Название'] = 'Ветчина и грибы'
pizza_4['На складе'] = 10
pizza_4['Состав'] = 'Томатная паста, грибы шампиньоны, качественная ветчина, сыр пармезан, тесто дрожжевое'
pizza_4['Цена'] = 1199

pizza_5 = {}
pizza_5['Название'] = 'Оливкая'
pizza_5['На складе'] = 25
pizza_5['Состав'] = 'Состав оливковой пиццы: томатная паста, сыр пармезан, консервированные оливки, тесто дрожжевое'
pizza_5['Цена'] = 899



doppizzas = ["Пицца барбекью","четыре сезона","Деревенская","Фирменная","Маргарита"]
print ("Скоро в продаже! ") 
number=1

for x in doppizzas :
    print(str(number)+"." +x) 
    number=number+1


sauces = ["Брусничный соус","Сырный соус","Чесночный соус","Томатный соус","Острый соус (из перца чили)"]
price_sauces = [30,30,30,30,50]


coctails = ["Молочный коктейль","Шоколадный коктейль","Клубничный коктель"]
price_coctails = [299,399,299]

gazirovki = ["Кока-кола","Фанта","Пепси","Оригинальная кока-кола"]
price_gazirovki = [69,89,99,399]

soki = ["Яблочный сок","Вишневый сок","Апельсиновый сок"]
price_soki = [70,99,399]


pizzas = [pizza_1, pizza_2,pizza_3,pizza_4,pizza_5]
pizzas_nasklade = [10,20,15,10,25]
pizzas_description = [
    "Состав пепперони: томатная паста, сыр пармезан, колбаса пеперони",
    "Состав сырной пиццы: томатная паста, сыр моцарелла.",
    "Состав пиццы капричиозы: томатная паста,сыр пармезан,помидоры черри,грибы шампиньоны.",
    "Томатная паста, грибы шампиньоны, качественная ветчина, сыр пармезан",
    "Состав оливковой пиццы: томатная паста,сыр пармезан,консервированные оливки. "
    ]
price_pizzas = [999,474,888,1199,899]
order_number=1


while True:   

    print("Важно!: Дальше 50 км пиццу не доставляем!1 км доставки больше 3 км стоит 100 рублей. 1 км доставки до трех км стоит 70 рублей.") 
    


    pizza_number = u.printSprositSpisok("Укажите номер пиццы:", pizzas,price_pizzas)
    print (pizzas[pizza_number-1])
    pizza_name = pizzas[pizza_number-1]
    pizza_nasklade = pizzas_nasklade[pizza_number-1]
    pizza_description = pizzas_description[pizza_number-1]
    print (pizza_description)
      
    countStroka = input("Сколько вам нужно этих пицц? ")
    while countStroka.isnumeric() == False or int(countStroka) < 0:
        print("Введие пожалуйста число от одного до десяти")
        countStroka = input("Сколько вам нужно этих пицц? ")
    
    pizzas_count = int(countStroka)
    if pizzas_count == 0:
        continue 
    if pizzas_count >pizza_nasklade:
        print("Вы превысили доступное кол-во.",pizza_name,"Всего доступно",pizza_nasklade)
        continue

    
    print()
    sizes = ["Маленькая","Средняя","Большая"]
    u.printSpisok("У нас есть несколько размеров пиццы", sizes)
    pizza_size= u.sprositSpisok ("Выберите размер пиццы: ", ['1','2','3'])
   
       
    pizza_base= input("Выберете тесто: Пышное-1.Тонкое-2  ")
    while pizza_base != "1" and pizza_base != "2": 
        print("Мы вас не понимаем.Введите заново. ")
        pizza_base= input("Выберете тесто: Пышное-1.Тонкое-2  ")
    

    sauce_number = 0
    sauce_name = ""
    sauce_cost = 0
    pizza_soys= u.sprositDaNet ("Вам нужен соус?") 
    if pizza_soys == "да":
        sauce_number = u.printSprositSpisok("Выберите номер соуса:", sauces,price_sauces)
        
# -1 чтобы все красиво записалось. Ячейки начинаются с 0. Чтоб в конечном итоге не было нуля пишется - 1.

        sauce_cost =price_sauces[sauce_number-1]
        sauce_name =sauces[sauce_number-1]
       
    sok_number = 0
    zazirovka_number = 0
    koktel_number = 0


    pizzas_napitki= u.sprositDaNet("Вам нужны напитки? ")   
    if pizzas_napitki == "да":
        pizza_napitki= u.sprositSpisok ("У нас есть соки,газировки и коктели. Соки-1. Газировки-2. Коктели-3.",['1','2','3']) 
       
        if pizza_napitki== "1":
            sok_number=u.printSprositSpisok("Выберите номер сока:", soki, price_soki)
             

      
        if pizza_napitki == "2":
            zazirovka_number=  u.printSprositSpisok("Выберите номер газировки:", gazirovki, price_gazirovki)
           

        if pizza_napitki == "3":
            koktel_number=u.printSprositSpisok("Выберите номер коктейля:", coctails,price_coctails)
           
    distanse= 0
    need_dostavka = u.sprositDaNet("Нужна ли доставка?: ") 
    if need_dostavka == "да":
        distanseStroka = input("Сколько до вас ехать?")
        while distanseStroka.isnumeric() != True:
            print("Введие пожалуйста именно число")
            distanseStroka = input("Сколько до вас ехать?")
        distanse = int(distanseStroka)
    pizza_price = price_pizzas[pizza_number-1]
    pizza_cost = pizzas_count * pizza_price

       # Здесь вычисляется цена с учетом размера пиццы.
    if pizza_size== "1":
        pizza_cost=pizza_cost*1
    elif pizza_size=="2":
        pizza_cost=pizza_cost* 1.3 # Тут вычисляется цена самой большой пиццы.(1.3 потомучто цена больше на 30%)
    elif pizza_size=="3":
        pizza_cost=pizza_cost* 1.6 # Тут вычисляется цена самой большой пиццы.(1.3 потомучто цена больше на 60%)

    if distanse==0:
    # Здесь вычисляется цена с учетом скидки.
        pizza_cost=pizza_cost*0.85

    dostavka_cost = 0
    if distanse <= 3:
        dostavka_cost=distanse*70
    elif distanse <= 50:
        dostavka_cost=distanse*100
    else:
        print("Дальше 50 км пиццу не доставляем!")
        distanse= int(input("Сколько до вас ехать?"))
    
    total= pizza_cost+dostavka_cost+sauce_cost*skidki


    if koktel_number>0:
        koktel_cost =price_coctails[koktel_number-1]
        total = total+koktel_cost
        koktel_name = coctails[koktel_number-1]
        print("Вы выбрали этот коктейль: "+koktel_name+" Его цена: "+str(koktel_cost ))
    

    if zazirovka_number>0:
        zazirovka_cost =price_gazirovki[zazirovka_number-1]
        total = total+zazirovka_cost
        zazirovka_name = gazirovki[zazirovka_number-1]
        print("Вы выбрали эту газировку: "+zazirovka_name+" Еe цена: "+str(zazirovka_cost ))

    if sok_number>0:
        sok_cost =price_soki[sok_number-1]
        total = total+sok_cost
        sok_name = soki[sok_number-1]
        print("Вы выбрали этот сок: "+sok_name+" Его цена: "+str(sok_cost ))
 
    
    if distanse==0:
        print("Вам скидка!!! Радуйтесь! 15%!")
    

    if pizza_soys == "да":
        print("Вы выбрали этот соус: "+sauce_name+" Его цена: "+str(sauce_cost ))   
    print ("Вы выбрали эту пиццу: "+pizza_name+" Ее количество:"+str(pizzas_count)+" Цена каждой пиццы:"+str(pizza_price)) 

    print("С вас",total,"рублей, номер вашего заказа:", order_number)
    drawpizza.drawZakaz  ("peperone", int (pizza_size)*20,pizzas_count,sauce_name)
    new_pizza_nasklade = pizza_nasklade-pizzas_count
    pizzas_nasklade[pizza_number-1]= new_pizza_nasklade

    next_order = u.sprositDaNet("Хотите сделать новый заказ?")
    if next_order== "нет":
        print("До свидания.") 
        exit()
    else:# Здесь нехт ордер равно да.
        order_number= order_number+1


    





