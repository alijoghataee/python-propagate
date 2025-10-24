from decorators import propagate


@propagate
def division(x: int, y: int):
    if x == 0 or y == 0:
        return ZeroDivisionError("there is an error")
    else:
        return x / y


num = division(4,1).exception("division error")
print(num)
num_1 = division(0,1).unwrap_or("test")
print(num_1)