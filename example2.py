def numbers():
    for i in range(1, 6):
        yield i

result = numbers()

for num in result:
    print(num)