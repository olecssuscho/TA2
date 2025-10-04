nums=[1,5,0,-3,6,10,95,56]

for n in range(len(nums)):
    for s in range(len(nums)):
        if nums[n]>nums[s]:
            temp=nums[n]
            nums[n]=nums[s]
            nums[s]=temp
    print(nums)



