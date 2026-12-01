def greet(n):
    for i in range(1,n+1):
        yield i 
result = greet(10)
for num in result:
    print(num)