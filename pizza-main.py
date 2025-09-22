pizza_name= input("Выберите пиццу(пеперони-1,сырная-2,капричиоза-3): ")

pizza_size= input("Выберите размер(30-40): ")
need_dostavka= input("Нужна ли доставка?: ")
distanse= 0
if need_dostavka == "да":
    distanse= int(input("Сколько до вас ехать?"))
peperone_price=1499 
chees_price= 999
caprichioza_price= 1699
pizza_cost=0
if pizza_name== "1":
    pizza_cost=peperone_price
elif pizza_name== "2":
    pizza_cost=chees_price
elif pizza_name=="3":
    pizza_cost= caprichioza_price
else:
    print("Чепуха!")
    exit()

if pizza_size== "30":
    pizza_cost=pizza_cost*1
elif pizza_size=="40":
    pizza_cost=pizza_cost* 1.3
else:
    print("Неправильный размер пиццы")
    exit()
    
if distanse==0:
    pizza_cost=pizza_cost*0.85

dostavka_cost = 0
if distanse <= 3:
    dostavka_cost=distanse*70
elif distanse <= 50:
    dostavka_cost=distanse*100
else:
    print("Дальше 50 км пиццу не доставляем!")
total= pizza_cost+dostavka_cost
if distanse==0:
    print("Вам скидка!!! Радуйтесь! 15%!")
print("С вас",total,"рублей")