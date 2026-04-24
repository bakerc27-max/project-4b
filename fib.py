def fib(num):
    """Returns corresponding Fibonacci number to given position"""
    first = 1
    second = 1
    
    for i in range(num - 1):
        next_num = first + second
        first = second
        second = next_num
        
    return first
