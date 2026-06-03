import threading

prime_numbers = []

def is_prime(number):
    if number < 2:
        return

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return

    prime_numbers.append(number)


num_list = [17, 41, 39, 50, 20, 19, 51]

threads = []

for num in num_list:
    thread = threading.Thread(
        target=is_prime,
        args=(num,)
    )

    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print(prime_numbers)
