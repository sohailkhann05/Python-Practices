# f = open("D:/wamp64/www/temp/Python/file_io/demo.txt", "r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

# with open('D:/wamp64/www/temp/Python/file_io/practice.txt', 'w') as f:
#     f.write("Hi everyone we are learning File I/O using java. \n")
#     f.write("I like programming in java")

# with open('D:/wamp64/www/temp/Python/file_io/practice.txt', 'r') as f:
#     data = f.read()
# new_data = data.replace("java", 'python')
# with open('D:/wamp64/www/temp/Python/file_io/practice.txt', 'w') as f:
#     f.write(new_data)

# def find_word_in_file():
#     find_word = 'learning'
#     with open('D:/wamp64/www/temp/Python/file_io/practice.txt', 'r') as f:
#         data = f.read()
#         if (data.find(find_word) != -1):
#             print('Exists')
#         else:
#             print('Does not exist')

# def check_for_line():
#     find_word = 'learning'
#     flag = True
#     line_no = 1
#     with open('D:/wamp64/www/temp/Python/file_io/practice.txt', 'r') as f:
#         while flag:
#             data = f.readline()
#             if (find_word in data):
#                 print(line_no)
#                 flag = False
#                 return
#             line_no += 1

count = 0
with open('D:/wamp64/www/temp/Python/file_io/practice.txt', 'r') as f:
    data = f.read()

    nums = data.split(',')
    for n in nums:
        if (int(n) % 2 == 0):
            count += 1
print(count)