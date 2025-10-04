nums=[1,5,0,-3,6,10,95,56]
key=int(input("Введіть число для пошуку: "))
for num in nums:
    if num==key:
        print("Число є у списку")
        break 
else:
    print("Числа немає у списку")
