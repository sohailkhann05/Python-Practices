# n = int(input('Enter the natural number to find the factorial:'))
# fact = 1
# i = 1
# while i <= n:
#     fact *= i
#     i += 1
# print(f'The factorial of {n} is: ', fact)

n = int(input('Enter the natural number to find the factorial:'))
fact = 1
for i in range (1, n + 1):
    fact *= i
print(f'The factorial of {n} is: ', fact)
