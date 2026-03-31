while True:
    #Asks the user to input a number N and initialises list of prime numbers and sum of squares of primes.
    n = int(input("Please input a number: "))
    prime_list = []
    sum_of_prime_squares = 0

#Defines prime numbers and adds it to a list if it's prime
    for num in range(2, n + 1):
        is_prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime_list.append(num)

#Calculates the sum of the squares of all the prime numbers between 1 and N
    for prime in prime_list:
        sum_of_prime_squares += prime ** 2

#Prints out the list of prime numbers and the sum of squared numbers
    print("Prime numbers between 1 and", n, "are:", prime_list)
    print("Sum of the squares of prime numbers:", sum_of_prime_squares)

#Asks the user if they want to compute a new sum of squared numbers. If yes, the program repeats. 
    again = input("Do you want to compute a new sum of squared numbers? (yes/no): ")
    if again.lower() != "yes":
        break
