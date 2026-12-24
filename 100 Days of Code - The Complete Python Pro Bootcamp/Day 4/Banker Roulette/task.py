import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

# random.shuffle(friends)
friend_picked = random.randint(0,4)
print(friends[friend_picked])