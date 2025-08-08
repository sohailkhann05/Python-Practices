# Example 1
# i = 1
# while i <= 100:
#     print(i)
#     i += 1

# Example 2
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1

# Example 3
# num = int(input('Enter a number to print its multiplication upto x 10: '))
# i = 1
# while i <= 10:
#     print(f"{num} x {i} = ", num * i)
#     i += 1

# Example 4
# list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# count = len(list) - 1
# while count != 0:
#     print(list[count])
#     count -= 1

# Example 5
tup = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print('You have Tuple: ', tup)
x = int(input('Enter a number to search: '))
count = len(tup)
i = 0
while i < count:
    if tup[i] == x:
        print('The number exists on index: ', i)
        break
    i += 1
else:
    print('The number does not exist')