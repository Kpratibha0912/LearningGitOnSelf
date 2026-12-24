# student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
# # print(range(1, 10))
#
# total_score = sum(student_scores)
# print(total_score)
#
# total_sum = 0
#
# # With for loop for list
# for score in student_scores:
#     total_sum += score
# print(f"Total sum with for loop solution: {total_sum}")

scores_list = [8, 65, 89, 86, 55, 91, 64, 89]

highest_score = 0
# length_of_list = len(scores_list)
# print(length_of_list)
# # Find the highest score
# scores_list.sort()
# print(scores_list)
# print(f"The highest score is {scores_list[-1]}")

for score in scores_list:
    if score > highest_score:
        highest_score = score
print(highest_score)
