def add (x,y):
    return x+y 

def concatenate(x, y):
    return str(x) + str(y)

def operate(operation, x, y):

    """

    :param operation:
    :param x:
    :param y:
    :return:
    """

    return operation (x, y)
    
result_sum = operate(add, x=3, y=5)
result_concatenate = operate(concatenate, x="hello", y="World")


