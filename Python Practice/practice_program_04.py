if __name__ == '__main__':
    n = int(input("Enter the number of elements in the array: "))
    arr = map(int, input("Enter the elements of the array separated by space: ").split())
    second_highest_score = 0
    array_list = list(arr)
    array_list.sort()
    print(array_list)
    # print(array_list[-2])
    for i in range(1,n):
        if array_list[-i] == array_list[-(i+1)]:
            second_highest_score = array_list[-(i+2)]

        else:
            second_highest_score = array_list[-(i+1)]
            break
    print(second_highest_score)




