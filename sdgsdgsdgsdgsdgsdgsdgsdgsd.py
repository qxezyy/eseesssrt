import math
#Первая часть
print('Возможные операции в арифметике')
list1=('+','-','*','/','//','%','**')
print(list1)

#Вторая часть
print('Возможные операции в сравнении')
list2=('==','!=','>','<','>=','<=')
print(list2)

#Третья часть
print('Возможные побитовые операции')
list3=('&','|','^','~','<<','>>')
print(list3)

#Четвертая часть
print('Возможные операции со списками')
list4=('in', 'not in')
print(list4)

#Пятая часть
print('Возможные операции с тождественностью')
list5=('is', 'is not')
print(list5)

symbol=str(input('Введите вид операции'))
if symbol=='~':
    z=int(input('Введите нужное число'))
else:   
    x=int(input('Введите первое число'))
    y=int(input('Введите второе число'))

#Первая часть

#Случай первый - сложение 
if symbol=='+':
    result=x+y
    print(result)
#Случай второй - вычитание 
elif symbol=='-':
    result=x-y
    print(result)
#Случай третий - умножение 
elif symbol=='*':
    result=x*y
    print(result)
#Случай четвёртый - деление
elif symbol=='/':
    if y==0:       
        print('на 0 делить нельзя')
    else:
        result=x/y
        print(result)
#Случай пятый - целочисленное деление
elif symbol=='//':
    if y==0:       
        print('на 0 делить нельзя')
    else:
        result=x//y
        print(result)
#Случай шестой - остаток от деления
elif symbol=='%':
     result=x%y
     print(result)
#Случай седьмой - возведение в степень
elif symbol=='**':
     result=x**y
     print(result)

#Вторая часть

#Случай первый - равно
if symbol=='==':
    result=x==y
    print(result)
#Случай второй - не равно
elif symbol=='!=':
    result=x!=y
    print(result)
#Случай третий - больше
elif symbol=='>':
    result=x>y
    print(result)
#Случай четвертый - меньше
elif symbol=='<':
    result=x<y
    print(result)
#Случай пятый - больше или равно
elif symbol=='>=':
    result=x>=y
    print(result)
#Случай шестой - меньше или равно
elif symbol=='<=':
    result=x<=y
    print(result)

#Третья часть

#Случай первый - и
if symbol=='&':
    result=x&y
    print(result)
#Случай второй - или
elif symbol=='|':
    result=x|y
    print(result)
#Случай третий - исключающее или
elif symbol=='^':
    result=x^y
    print(result)
#Случай четвертый - сдвиг влево
elif symbol=='<<':
    result=x<<y
    print(result)
#Случай пятый - сдвиг вправо
elif symbol=='>>':
    result=y>>x
    print(result)
#Случай шестой - не
if symbol=='~':
    result=~z
    print(result)

#Четвертая часть

elif symbol=='in':
    i = str(input('Введите операцию из предложенных, чтобы проверить существует ли она'))
if i in (list1,list2,list3,list4):
    print('Такая операция является возможной к выполнению')
else:
    print('Такая операция невозможна к выполнению')

#Пятая часть

if symbol=='is':
    h=int(input('Введите числа для проверки тождественности'))
if x is y:
    print('Тождественны')
else:
    print('Не тождественны')
if symbol=='is not':
    r=int(input('Введите числа для проверки не тождественности'))
if x is not y:
    print('Не тождественны')
else:
    print('Тождественны')