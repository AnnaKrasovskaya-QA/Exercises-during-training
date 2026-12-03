# Напишите функцию, которая будет принимать строку, а возвращать ее задом наперед.
# Можете написать несколько реализаций, если придумаете)
text = 'Строка задом наперед'


def reverse_string(text):
    return text[::-1]


print(reverse_string(text))


def reverse_string2(text):
    text2 = []
    for i in text:
        text2.append(i)
    text2.reverse()
    text2 = ''.join(text2)
    return text2


print(reverse_string2(text))


# Напишите функцию, которая будет принимать строку, а возвращать такую же строку, но в ней определенные слова из черного списка будут заменяться на набор символов *.
# Падежи проверять не обязательно.
# Пример: "Вот мой пароль: password" -> "Вот мой пароль: ********"
bad_words = ['password', 'admin']
message = 'Привет! Мой логин: admin а мой пароль: password пишу еще раз, мой логин: admin а мой пароль: password'


def check_messages(message):
    check_messages = message.split()
    right_message = []
    for m in check_messages:
        print(m)
        if m in bad_words:
            right_message.append(len(m) * '*')
        else:
            right_message.append(m)
    return ' '.join(right_message)


print(check_messages(message))


# Напишите функцию "конвертер валют", которая будет принимать два аргумента: количество рублей и курс доллара.
# Возвращать она будет ту же сумму рублей, но в долларах
def conversion(rub, rate):
    if rub > 0 and rate > 0:
        return rub / rate


print(conversion(50, 100))


# Напишите функцию "Валидатор мобильных телефонов". Она будет принимать строку и проверять, соответствует ли она корректному российскому номеру телефона (начинается с +7 или 8 и содержит после них еще 10 цифр).
# Строка может содержать пробелы и дефисы. Функция должна возвращать чистый номер (например "89991234567"), если он корректный, и строку
# "Ошибка: неверный формат", если номер не прошел проверку (например, содержал букву, меньше или больше цифр и др.)
number = '+7 908 737 33-22'


def number_verification(number):
    number_check = number.replace(' ', '')
    number_check = number_check.replace('-', '')
    clean_number = ''
    if len(number_check) == 12 and number_check[0] == '+' and number_check[1] == '7':
        clean_number += '8'
        number_check = number_check.replace('+7', '')
        if number_check.isdigit() and len(number_check) == 10:
            clean_number += number_check
            return clean_number
        else:
            return 'Ошибка: неверный формат'
    elif len(number_check) == 11 and number_check[0] == '8' and number_check.isdigit():
        clean_number += number_check
        return clean_number
    else:
        return 'Ошибка: неверный формат'


print(number_verification(number))
