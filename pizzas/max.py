pizza_0 = {}
pizza_0['Название'] = 'Пепперони'
pizza_0['На складе'] = 10
pizza_0['Состав'] = 'Состав пепперони: томатная паста, сыр пармезан, колбаса пеперони, тесто дрожжевое'
pizza_0['Цена'] = 999


pizza_1 = {}
pizza_1['Название'] = 'Сырная'
pizza_1['На складе'] = 20
pizza_1['Состав'] = 'Состав сырной пиццы: томатная паста, сыр моцарелла, тесто дрожжевое'
pizza_1['Цена'] = 474


pizza_2 = {}
pizza_2['Название'] = 'Капричиоза'
pizza_2['На складе'] = 15
pizza_2['Состав'] = 'Состав пиццы капричиозы: томатная паста, сыр пармезан, помидоры черри, грибы шампиньоны, тесто дрожжевое'
pizza_2['Цена'] = 888


pizza_3 = {}
pizza_3['Название'] = 'Ветчина и грибы'
pizza_3['На складе'] = 10
pizza_3['Состав'] = 'Томатная паста, грибы шампиньоны, качественная ветчина, сыр пармезан, тесто дрожжевое'
pizza_3['Цена'] = 899


chislo1=int(input('Введите число: '))
chislo2=int(input('Введите 2-ое число: '))
spisok=range(chislo1,chislo2)
for i in spisok:
    x=str(i)
    y=len(x)-1
    z=x[y]
    if z == "5" or z == '3':
        print(i)

exit()







names = ['Есения','Рома','Катенька','Максик','Тая','Дедушка']
count = (len( names))
for number in range(count):
    

    name = (names[number])
    print (name)
    print(number)
exit()




a = 5
print(type(a))




thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)








thisdict = {
  "brand": "pizzas",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["brand"])



















































import turtle

t = turtle.Turtle()
t.shape("turtle")


# Свой код вводите ниже
t.speed(100)
t.color("red")
t.forward(150)

print("примеьтим")
input("выйти?")



