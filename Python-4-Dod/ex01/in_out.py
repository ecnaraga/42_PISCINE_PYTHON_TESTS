# from math import pow

def square(x: int | float) -> int | float:
    """
Return x^2
    """
    return x * x


def pow(x: int | float) -> int | float:
    """
Return result of x^x
Formula : a^b = e^(b * ln(a))
    """
    def factorielle(n: int) -> int:
        """
Return result of factorial of x
Formula : x! = 1 * 2 * 3 * ... * x
        """
        if n == 0 or n == 1:
            return 1
        return n * factorielle(n - 1)

    def pow_int(n: int | float, e: int) -> int | float:
        res = 1
        for _ in range(e):
            res = res * n
        return res

    def exponentielle(n: int | float, e=0) -> int | float:
        """
Return nb d'euler power n using using Taylor series:
1 + (n^2 / 2!) + (n^3 / 3!) + (n^4 / 4!) + ...
        """
        if e == 40:
            return 0
        if e == 0:
            return 1 + exponentielle(n, e + 1)
        if e == 1:
            return n + exponentielle(n, e + 1)
        return pow_int(n, e)/factorielle(e) + exponentielle(n, e + 1)

    def ln(n: int | float) -> int | float:
        """
Return natural logarythme of n, using Taylor series
Formula : ln(x) = 2((x - 1)/(x + 1) + (1/3) * ((x - 1)/(x + 1))^3
                + (1/5) * ((x - 1)/(x + 1))^5 + ...)
        """
        x = (n - 1)/(n + 1)

        def Taylor_series(x: int | float, e=1) -> int | float:
            """
Formula : x + (x^3 / 3) + (x^5 / 5) + ...
            """
            if e > 60:
                return 0
            return pow_int(x, e)/e + Taylor_series(x, e + 2)

        return 2*Taylor_series(x)

    return (exponentielle(x * ln(x)))


def outer(x: int | float, function) -> object:
    """
When executed, return an object with the inner method without calling it
The variables x, function and count will be remember in the object inner
when called in the future
    """
    count = 0
    # print("OUTER")

    def inner() -> float:
        """
Inner method is returning the result of the method passed when called
        """
        # print("INNER")
        # non local tells we're going to reassign the value of the variable of
        # the parent method
        nonlocal x
        nonlocal count
        x = function(x)
        count += 1
        return x
    return inner
