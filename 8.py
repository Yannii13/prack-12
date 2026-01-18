import random
nums = [random.randint(1, 100) for _ in range(5)]
print(f"До: {nums}")
min_idx = 0
for i in range(1, 5):
    if nums[i] < nums[min_idx]:
        min_idx = i
nums[0], nums[min_idx] = nums[min_idx], nums[0]
print(f"После: {nums}")