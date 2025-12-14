


def calculate(x:float, y:float, operator:str='plus'):
    """
    plus, subtract, divide and multiply 2 numbers
    :param x:
    :param y:
    :param operator:
    :return:
    """
    if operator.lower() =='plus':
        return {'answer':x+y,
                'explanation': f'{x} + {y} = {x+y}'}
    elif operator.lower() =='subtract':
        return {'answer':x-y,
                'explanation': f'{x} - {y} = {x-y}'}
    elif operator.lower() =='multiply':
        return {'answer':x * y,
                'explanation': f'{x} * {y} = {x*y}'}
    elif operator.lower() =='divide':
        if y == 0:
            return {'error': 'division_by_zero',
                'explanation': 'the denominator cannot be 0'}
        else:
            return {'answer':x / y,
                'explanation': f'{x} / {y} = {x/y}'}

if __name__ == '__main__':
    print(calculate.__name__)
    print(calculate.__annotations__)
