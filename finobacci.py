#This code is finobacci
def fibonacci(n):
    if n <=0:
        return "Input must be a positive integer."
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        fib_sequence = [0, 1]
        for i in range(2, n):
            next_value = fib_sequence[i - 1] + fib_sequence[i - 2]
            fib_sequence.append(next_value)
        return fib_sequence

    
n = int(input("Enter the number of Fibonacci numbers to generate: "))
fib_sequence = fibonacci(n)
print("Fibonacci sequence:", fib_sequence)

