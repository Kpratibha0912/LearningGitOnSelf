if __name__ == '__main__':
    n = int(input("Enter a number between 1 and 150: "))
    if 1<=n<=150:
        for i in range(1,n+1):
            print(i, end="")
    else:
        print("Please enter a number between 1 and 150")