nums=[10,20,30,40,50]

rotated=[nums[-1]]+nums[:-1]
print("original",nums)
print("Rotated ",rotated)

d=7;
d=d%len(nums)#normalize the steps
rotate_clockwise=nums[-d:]+nums[:-d]

print("Rotated ",rotate_clockwise)