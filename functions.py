# def calculate_factorial(n):
#     fact = 1
#     for i in range (1, n + 1):
#         fact *= i
#     print(fact)

# calculate_factorial(5)

# def print_list(list):
#     for item in list:
#         print(item, end = "")

# def print_length(list):
#     print(len(list))

# recursive functions
# def show(n):
#     if (n == 0):
#         return
#     print(n)
#     show(n-1)

# def sum_natural_numbes(n):
#     if (n == 0):
#         return 0
#     return sum_natural_numbes(n - 1) + n

# sum = sum_natural_numbes(5)
# print(sum)

def print_list(list, index):
    if (index == len(list)):
        return
    print(list[index])
    return print_list(list, index + 1)

list = [1, 2, 3, 4, 5]
print_list(list, 0)
