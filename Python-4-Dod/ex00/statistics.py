def ft_statistics(*args, **kwargs) -> None:
    """
Print the statistics asked in the kwargs parameters for the vector which elements are passed in the args parameter 
Availables statistics are mean, median, quartile, std, var
:param args: elements of the vector
:param kwargs: statistics asked
    """
    def quick_sort(to_sort):
        """
Return a sorted list
        """
        if len(to_sort) <= 1:
            return to_sort
        pivot = to_sort[len(to_sort) // 2]  # //2 =>Division entiere (3//2 = 1)
        left = [x for x in to_sort if x < pivot]
        middle = [x for x in to_sort if x == pivot]
        right = [x for x in to_sort if x > pivot]
        return quick_sort(left) + middle + quick_sort(right)
    
    def sqrt(n):
        """
Calculate and return the square of n with the Newton-Raphson method:
At the begining, square = n, then more you iterate on new_square = (old_square + n/old_square) / 2, more you're closed to the real square
        """
        if n == 0:
            return 0
        x = n
        for _ in range(20):
            x = (x + n / x) / 2
        return x

    def f_mean(args, do_print=True):
        """
Print and return the mean of a vector
        """
        try:
            mean = 0
            for x in args:
                mean += x
            mean = mean / len(args)
            if do_print :
                print("mean :", mean)
            return mean
        except Exception:
            print("ERROR")

    def f_median(args):
        """
Print the median of a vector
        """
        try:
            median_list = quick_sort(list(args))
            print("median :", median_list[len(median_list) // 2])
        except Exception:
            print("ERROR")

    def f_quartile(args):
        """
Print the quartiles of a vector
        """
        try:
            quartile_list = quick_sort(list(args))
            quartile_list = [quartile_list[len(quartile_list) // 4], quartile_list[len(quartile_list) // 4 * 3]]
            print("quartile :", [f"{n:.1f}" for n in quartile_list])
        except Exception:
            print("ERROR")

    def f_std(args):
        """
Print the standard variation of a vector
        """
        try:
            std = sqrt(f_var(args, False))
            print("std: ", std)
        except Exception:
            print("ERROR")

    def f_var(args, do_print=True):
        """
Print and return the variation of a vector
        """
        try:
            var =f_mean(args, False)
            var_list = list(args)
            var_list = [(x - var) * (x - var) for x in args]
            var = f_mean(var_list, False)
            if do_print :
                print("var :", var)
            return var
        except Exception:
            print("ERROR")

    func = {'mean': f_mean,
            'median': f_median,
            'quartile': f_quartile,
            'std': f_std,
            'var': f_var}
    for x in kwargs:
        try:
            func[kwargs[x]](args)
        except Exception:
            pass

