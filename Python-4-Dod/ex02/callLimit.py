def callLimit(limit: int):
    """
Decorator with a parameter
    """
    count = 0

    def callLimiter(function):
        """
Inner : This method wraps the actual method function and uses the parameter
limit within its scope, and it's return by the Decorator
"function" argument is the method equipped with the decorator callLimit
        """
        def limit_function(*args, **kwds):
            """
Wrapper : Used to call the actual method function and it's returned
by the Inner
Defines the code to be executed before and after the method each time it's
called
            """
            nonlocal count
            res = None
            if count < limit:
                res = function(*args, **kwds)
            else:
                print("Error:", function, "call too many times")
            count += 1
            return res
        return limit_function
    return callLimiter
