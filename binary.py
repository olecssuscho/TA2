nums=[1,5,0,-3,6,10,95,56]
snums=sorted(nums)
key=int(input("Введіть число для пошуку: "))
min=0
max=len(snums)-1
found=False
while min<=max:
    med=int((max+min)/2)
    if key==snums[med]:
        print("Число найдено")
        found=True
        break
    if key>snums[med]:
        min=med+1
    elif key<snums[med]:
        max=med-1
if not found:
 print("Число не найдено")

