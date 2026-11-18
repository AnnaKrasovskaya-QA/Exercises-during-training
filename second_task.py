#Реализуйте функцию split() с помощью циклов, конкантенации строк, списков и их функций

s = input('Введите текст: ')
separator = input('Введите разделитель: ')
s_2 = ''
result = []


for i in range(len(s)):
    if s[i] != separator:
        s_2 += s[i]
    else:
        result.append(s_2)
        s_2 = ''

result.append(s_2)
print(result)


print(s.split(' '))


