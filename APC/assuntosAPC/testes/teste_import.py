
import doctest

def soma (x=0, y=0): #nao tem erro, se nao definir 2o valor, ele será 0 (elemento neutro da soma)
    '''
    >>> soma(2,3)
    5
    >>> soma(2)
    2
    >>> soma(1,1)
    1
    '''
    return x + y


doctest.testmod()
