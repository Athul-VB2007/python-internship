#COUNT THE NUMBER OF VOWELS AND CONSONANTS
def count_vowels_consonants(text):
    vowels = 0
    consonants = 0
    for i in text.lower():
        if i.isalpha():
            if i in "aeiou":
                vowels = vowels + 1
            else:
                consonants = consonants + 1
    print("Vowels:", vowels)
    print("Consonants:", consonants)


#CHECK WHETHER A STRING IS AN ISOGRAM
def is_isogram(text):
    seen = ""
    for i in text.lower():
        if i.isalpha():
            if i in seen:
                return False
            seen = seen + i
    return True


#FIND THE LONGEST WORD IN A SENTENCE
def longest_word(text):
    words = text.split()
    longest = words[0]
    for i in words:
        if len(i) > len(longest):
            longest = i
    return longest


#REMOVE ALL PUNCTUATION FROM A STRING
def remove_punctuation(text):
    result = ""
    for i in text:
        if i.isalnum() or i.isspace():
            result = result + i
    return result


#REPEAT EVERY CHARACTER TWICE
def repeat_characters(text):
    result = ""
    for i in text:
        result = result + i + i
    return result


#FIND THE MISSING NUMBER
def find_missing_number(arr, n):
    total = n*(n+1)//2
    for i in arr:
        total = total - i
    return total


#FIND THE SECOND LARGEST NUMBER WITHOUT SORTING OR MAX
def second_largest(arr):
    largest = None
    second = None
    for i in arr:
        if largest == None or i > largest:
            second = largest
            largest = i
        elif i != largest:
            if second == None or i > second:
                second = i
    return second


#ROTATE A LIST TO THE LEFT BY K POSITIONS
def rotate_list(arr, k):
    if len(arr) == 0:
        return arr
    k = k % len(arr)
    return arr[k:] + arr[:k]


#MOVE ALL ZEROS TO THE END OF A LIST
def move_zeros(arr):
    result = []
    count = 0
    for i in arr:
        if i == 0:
            count = count + 1
        else:
            result.append(i)
    for i in range(count):
        result.append(0)
    return result


#FIND COMMON ELEMENTS IN TWO LISTS WITHOUT SETS
def common_elements(a, b):
    result = []
    for i in a:
        for j in b:
            if i == j:
                result.append(i)
                break
    return result


#FIND THE NTH FIBONACCI NUMBER USING RECURSION
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)


#CHECK WHETHER A NUMBER IS PERFECT
def is_perfect_number(num):
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total = total + i
    if total == num and num > 1:
        return True
    else:
        return False


#FIND THE SUM OF DIGITS USING RECURSION
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n//10)


#FIND GCD OF A LIST OF NUMBERS
def gcd_list(arr):
    result = abs(arr[0])
    for i in arr[1:]:
        a = result
        b = abs(i)
        while b != 0:
            temp = b
            b = a % b
            a = temp
        result = a
    return result


#FIND PRIME FACTORS OF A NUMBER
def prime_factors(n):
    result = []
    i = 2
    while i <= n:
        if n % i == 0:
            result.append(i)
            n = n // i
        else:
            i = i + 1
    return result


#MERGE TWO DICTIONARIES AND ADD COMMON VALUES
def merge_dicts(a, b):
    result = a.copy()
    for i in b:
        if i in result:
            result[i] = result[i] + b[i]
        else:
            result[i] = b[i]
    return result


#FIND THE FIRST NON-REPEATING CHARACTER
def first_non_repeating(text):
    for i in text:
        count = 0
        for j in text:
            if i == j:
                count = count + 1
        if count == 1:
            return i
    return None


#INVERT A DICTIONARY AND GROUP DUPLICATE VALUES
def invert_dict(d):
    result = {}
    for i in d:
        value = d[i]
        if value not in result:
            result[value] = []
        result[value].append(i)
    return result


#FIND STUDENTS WHO SCORED ABOVE AVERAGE
def above_average(students):
    total = 0
    for i in students:
        total = total + students[i]
    if len(students) == 0:
        return []
    average = total / len(students)
    result = []
    for i in students:
        if students[i] > average:
            result.append(i)
    return result


#GROUP WORDS BY THEIR STARTING CHARACTER
def group_words(words):
    result = {}
    for i in words:
        if i != "":
            first = i[0]
            if first not in result:
                result[first] = []
            result[first].append(i)
    return result