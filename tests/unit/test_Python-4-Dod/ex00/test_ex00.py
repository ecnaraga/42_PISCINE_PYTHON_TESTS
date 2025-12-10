import pytest
from ex00.statistics import ft_statistics

def test_ft_statistics_from_Python-4-Dod():
    a = ft_statistics(1, 42, 360, 11, 64, toto="mean", tutu="median", tata="quartile")
    assert a == 
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std", world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics("75", 450, 18, 597, 27474, 48575, ejfhhe="mean", ejdjdejn="mean")
    print("-----")
    ft_statistics(75, 450, 18, 597, 27474, 48575)
    print("-----")
    ft_statistics(75, toto="mean", tutu="median", tata="quartile")
    print("-----")