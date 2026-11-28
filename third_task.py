#Напишите функцию, которая будет принимать список слов, а возвращать длину его самого длинного слова. 
#Например дан список: ["One", "Two", "Three"] - функция должна вернуть 5, потому что самое длинное слово - Three имеет 5 символов

def count_characters(words):
    max_count = 0
    for i in range(len(words)):
        count_word = len(words[i])
        if count_word > max_count:
            max_count = count_word
    return max_count


w = input()
words = w.split(', ')
print(count_characters(words))

#Напишите функцию, которая принимает строку (английскую), а возвращает количество гласных букв в ней

vowel = ['a', 'e', 'i', 'o', 'u', 'y']

def search_vowel(en_text):
    count = 0
    en_text = en_text.lower()
    for i in en_text:
        if i in vowel:
            count += 1
    return count 


en_text = input()
print(search_vowel(en_text))

#Напишите функцию, которая принимает список чисел, а возвращает список, состоящий только из уникальных чисел входного списка. 
# Например: [1, 2, 3, 3, 4, 5, 5, 1, 6] -> [2, 4, 6]

def search_unique(numbers):
    unique = numbers.copy()
    count = 0
    for i in numbers:
        for n in numbers:
            if i == n: 
                count +=1        
        print(count, i)
        if count > 1:
            unique.remove(i)
        count = 0
    return unique



numbers = [1, 2, 3, 3, 4, 5, 5, 1, 6]
print(search_unique(numbers))