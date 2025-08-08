n = int(input('Enter the natural number to find the sum from 1 to n:'))
sum = 0
for i in range(1, n+1):
    sum += i
print(f'The sum upto {n} from 1 is: ', sum)

n = int(input('Enter the natural number to find the sum from 1 to n:'))
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1
print(f'The sum upto {n} from 1 is: ', sum)