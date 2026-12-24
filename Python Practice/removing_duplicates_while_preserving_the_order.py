def removing_duplicates(testdata):
    result = []

    for items in testdata:
        if items not in result:
            result.append(items)

    return result

testdata1 = [1, 2, 3, 2, 4, 1, 5]
result1 = removing_duplicates(testdata1)
print(result1)