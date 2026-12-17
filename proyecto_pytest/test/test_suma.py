import pytest 

def suma(a,b):  
    # funcion que suma 
    return a +b


def test_suma(): 
    assert suma(1, 2)== 3 
    assert suma(1, -1)== 0  


def test_suma_fail():
    assert suma(1,2)==4


