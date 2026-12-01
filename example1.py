def greet():
    yield 1
    yield 2
    yield 3
    yield 4

fun1 = greet()
print(next(fun1))
print(next(fun1))
print(next(fun1))
print(next(fun1))
print(next(fun1))


