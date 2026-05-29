#QNO.1
for i in range(1, 6):
    if i % 2 == 0:
        print(f"Number {i} is even.")
    else:
        print(f"Number {i} is odd.")

#QNO.2
lst = [10, 20, 30, 40]
total = 0

for num in lst:
    total += num
    print(f"Added {num}. Running total is {total}.")
print("Total Sum:", total)


# 3. 
student_names = ["Ram", "Hari", "Sita"]
print("Email Greetings Generated ")
for name in student_names:
    print(f"Hi {name}, your course approval is ready!")

# 4. 
chapters = [45, 30, 50, 40]
print("Book Chapter Summary.")
for i, pages in enumerate(chapters, start=1):
    print(f"Chapter {i} has {pages} pages.")

# 5. 
lst = [4, 5, 3, 2]
product = 1
for num in lst:
    product *= num
print(product)

# 6. 
for i in range(1, 11):
    print(f"11 x {i} = {11*i}")

# 7. 
lst = [3, 2, 1, 4, 5]
for i in range(len(lst)-1, -1, -1):
    print(lst[i])

# 8. 
a = [1,2,3,4,5]
b = [3,4,5,6,7]
for num in a:
    if num in b:
        print(num)

# 9. 
lst = [1,2,3,4]
for i in lst:
    if i == 1 or i == 4:
        print(i)

# 10. 
s = "programming"
result = ""
for ch in s:
    if ch.lower() not in "aeiou":
        result += ch
print(result)

# 11.
s = "Loops are Fun"
vowels = consonants = 0
for ch in s:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1
print("vowels:", vowels)
print("consonants:", consonants)

# 12. 
lst = [1,2,3,4,5]
odd = []
even = []
for num in lst:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print(odd, even)

# 13. 
num = 13
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

# 14. 
lst = [1,2,3,4,"a","b"]
int_list = []
str_list = []
for item in lst:
    if type(item) == int:
        int_list.append(item)
    else:
        str_list.append(item)
print(int_list, str_list)

# 15. 
s = "Python123"
letters = digits = 0
for ch in s:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
print("Letters:", letters, "Digits:", digits)

# 16. 
username = "admin"
password = "admin123"
if len(username) >= 5 and len(password) >= 8:
    print("Valid")
else:
    print("Invalid")

# 17. 
num = 8
print("Even" if num % 2 == 0 else "Odd")

# 18.
num = 5
fact = 1
for i in range(1, num+1):
    fact *= i
print(fact)

# 19.
for n in range(1, 9):
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")

# 20. 
lst = [1,2,3,4]
for num in lst:
    if num == 1 or num == 2:
        print(num)

# 21. 
total = 0
for i in range(1, 101):
    if i % 2 != 0:
        total += i
print(total)

# 22.
total = 0
for i in range(1, 101):
    if i % 2 == 0:
        total += i
print(total)

# 23. 
s = "Hello World Python"
count = 0
for ch in s:
    if ch == " ":
        count += 1
print(count)

# 24. 
lst = [1,2,3,4]
result = []
for num in lst:
    result.append(num**3)
print(result)

# 25. 
a = "programming"
print(a[::-1])

# 26. 
for i in range(50):
    if i > 7:
        break
    print(i)

# 27. 
for ch in "Python":
    print(ch)

# 28.
a = ["ram","shyam",1,2]
for item in a:
    if isinstance(item, str):
        print("Hello!", item)

# 29. 
a = ["ram","shyam",1,2]
new_list = []
for item in a:
    new_list.append("Dr." + str(item))
print(new_list)

# 30.
lst = [1,2,3,4,5]
new_list = []
for num in lst:
    new_list.append(num**2)
print(new_list)

# 31. 
lst1 = [111,32,-9,-45,-17,9,85,-10]
new_list = []
for num in lst1:
    if num > 0:
        new_list.append(num)
print(new_list)

# 32.
lst = [0,1,2,3,4,5,6]
for num in lst:
    if num == 3 or num == 6:
        continue
    print(num)

# 33. 
lst1 = [1,"a",2.5,True]
lst2 = []
for item in lst1:
    lst2.append(type(item))
print(lst2)

# 34.
for i in range(5):
    print(i)
else:
    print("Done")

# 35.
for i in range(105, 6, -7):
    print(i)

# 36. 
bad_chars = [';', ':', '!', '*']
string = "py;th* o:n ! ;py * t*h:o !n"
result = ""
for ch in string:
    if ch not in bad_chars and ch != " ":
        result += ch
print(result)

# 37.
numbers = [1,2,3,4,5,6,7,8,9]
even = odd = 0
for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even:", even, "Odd:", odd)

# 38. 
total = 0
for i in range(3, 100):
    if i % 3 == 0 or i % 5 == 0:
        total += i
print(total)

# 39. 
even_sum = odd_sum = 0
for i in range(1, 101):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i
print(even_sum, odd_sum)

# 40. 
my_list = [10, 20, 10, 30, 10, 40, 50]
target = 10
count = 0
for num in my_list:
    if num == target:
        count += 1
print(count)

