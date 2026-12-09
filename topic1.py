luck = 'Заголовок:'
always = 'Авторизация пользователя'

print(luck, always)
 
print("Пусть", luck, always, "будет с вами") # напиши код тут

message = 'Hello World!'
print(message)


browser = 'браузер'
login = 'логин'
 
# напишите ваш код ниже
print(browser)
print(login)

environment = 'Окружение:'
browser = 'Яндекс.Браузер'
resolution = '800x600'
 
# напиши код ниже
print(environment, browser, resolution)

#"Откройте окно браузера и введите значение в поле поиска."
windows = 'окно'
field = 'поле'
print('Откройте', windows, 'браузера и введите значение в', field, 'поиска.')

PI = 3.1415900001
print(PI)

autotests_completed_yesterday = 425
autotests_completed_today = 100
 
# Вычисли сумму здесь: вместо многоточия напиши выражение,
# суммирующее количество шагов за два дня
autotests_completed_sum = autotests_completed_yesterday + autotests_completed_today
 
print('Сколько автотестов выполнено за два дня?')
print(autotests_completed_sum)

print('----')

futbol_match = 90
futbol_taim = 45

print((futbol_match * 5 + futbol_taim * 2) // 60)


print((5 * 90 + 2 * 45) // 60) # сделай расчёты здесь

print(894 % 100 // 10) 

number = 894
 
# определи вторую цифру в числе number с помощью операций % и //
second = number % 100 // 10
 
# определи чётность second и выведи результат операции
print(second % 2)



#Тест-кейс «Авторизация» завершён со статусом PASSED.

name = 'Авторизация'
status = 'PASSED'
 
# допиши команду
print("«" + name + "»" + " завершён со статусом " + status)


day = 'Сегодня'
weather = 'солнечно'
 
print(f'{day} будет {weather}')
 
# Получится «Сегодня будет солнечно»

print(f'Фигурные скобки: {{}}')

#«Тест-кейс "Авторизация" завершён со статусом PASSED


name = 'Авторизация'
status = 'PASSED'
 
# допиши команду
print(f'«Тест-кейс "{name}" завершён со статусом {status}».')



#age = 30
#phrase = 'мне сегодня ' + age + ' лет'
#print(phrase)


age = 30
phrase = 'мне '
print(f'мне сегодня {age} лет')

#Преобразование строк в числа 

biscuit = 50
candies = '190'
 
print(biscuit + int(candies)) # Напиши код здесь

total = 240
text = 'Сумма покупки составляет '
rubles = ' рублей'
 
print(f'({text + str(total) + rubles}') # Напиши код здесь


count = 5
message = 'Завершено ' + str(count) + ' тестов'  # Допиши код здесь
print(message)

passed = 3
failed = '2'
count = passed + int(failed) # Здесь нужно подсчитать общее количество выполненных тестов

 
message_result = 'Завершено ' + str(count) + ' тестов'  # Здесь используй переменную count
message_details = 'Успешно выполнено: ' + str(passed) + ', упало в ошибку: ' + failed # Здесь используй переменные passed и failed
print(message_result)
print(message_details)

#Дробные числа

speed_ms = 299792458
 
# значение переменной speed_kmh преобразуй в тип int
speed_kmh = int(speed_ms * 3600 / 1000)
 
# Когда ты всё сделаешь правильно - следующая строка выведет результат. Не изменяй её
print('Скорость света равна', speed_kmh, 'км/ч')



speed_ms = 299792458
distance_km = '150000000'
 
# значение переменной time_s преобразуй в тип int
time_s = int(int(distance_km) * 1000 / speed_ms)
 
print('Солнечный свет достигнет Земли за', time_s, 'секунд')



snake = '38.2'
parrots = 248
 
result =  int(parrots / float(snake)) #допиши тут код — всё одной строчкой
 
print('В вагоне можно положить в ряд', result, 'питонов')



snake = '38.2'
parrots = 248
 
result = int(248 / float(snake))#допиши тут код — всё одной строчкой
 
print('В вагоне можно положить в ряд', result, 'питонов')