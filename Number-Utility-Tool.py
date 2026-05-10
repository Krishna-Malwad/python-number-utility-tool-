# Number Utility Tool

while True:
    print('''
1 = Check Palindrome
2 = Count Digits
3 = Sum of Digits
4 = Reverse number
5 = Check even/odd
6 = Print table
7 = Check Armstrong
8 = Exit
''')

    user = int(input('Enter your choice: '))

# 1. Palindrome
    if user == 1:
        a = int(input('Enter a number: '))
        temp = a
        rev = 0

        while a > 0:
            digit = a % 10
            rev = rev * 10 + digit
            a = a // 10

        if rev == temp:
            print('Palindrome')
        else:
            print('Not Palindrome')

# 2. Count digits
    elif user == 2:
        a = int(input('Enter a number: '))

        if a == 0:
            print('Digits = 1')
        else:
            count = 0
            while a > 0:
                a = a // 10
                count += 1
            print('Digits =', count)

# 3. Sum of digits
    elif user == 3:
        a = int(input('Enter a number: '))

        if a == 0:
            print('Sum = 0')
        else:
            total = 0
            while a > 0:
                digit = a % 10
                total += digit
                a = a // 10
            print('Sum =', total)

# 4. Reverse number
    elif user == 4:
        a = int(input('Enter a number: '))

        if a == 0:
            print('Reverse = 0')
        else:
            rev = 0
            while a > 0:
                digit = a % 10
                rev = rev * 10 + digit
                a = a // 10
            print('Reverse =', rev)

# 5. Even / Odd
    elif user == 5:
        a = int(input('Enter a number: '))

        if a % 2 == 0:
            print('Even number')
        else:
            print('Odd number')

# 6. Table
    elif user == 6:
        a = int(input('Enter a number: '))
        print('Table of', a)

        i = 1
        while i <= 10:
            print(a, 'x', i, '=', a * i)
            i += 1

# 7. Armstrong
    elif user == 7:
        a = int(input('Enter a number: '))
        temp = a

        # count digits
        if a == 0:
            digits = 1
        else:
            digits = 0
            while a > 0:
                a = a // 10
                digits += 1

        # calculate sum
        total = 0
        num = temp
        while num > 0:
            digit = num % 10
            total += digit ** digits
            num = num // 10

        if total == temp:
            print('Armstrong number')
        else:
            print('Not Armstrong')

# 8. Exit
    elif user == 8:
        print('Thanks for visiting')
        break

# Invalid choice
    else:
        print('Invalid choice, try again')