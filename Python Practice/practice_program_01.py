if __name__ == '__main__':
    n = int(input("Enter a number between 1 and 20: "))
    list_of_numbers = []
    if 1 <= n <= 20:
        for i in range(0, n):
            list_of_numbers.append(i)
    for i in list_of_numbers:
        print(i ** 2)
