nums=[1,5,0,-3,6,10,95,56]

for n in range(len(nums)):
    min=n
    for s in range(min+1,len(nums)):
        if nums[s]<nums[min]:
            min=s
    temp=nums[n]
    nums[n]=nums[min]
    nums[min]=temp   
    print(nums)

