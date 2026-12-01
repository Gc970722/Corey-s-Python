nums=[1,2,3,4,5,6]

# break
print('\n break')
for num in nums:
  if num  == 5:
    print(f'found {num}')
    break;  # comes out of the for loop
  else:
    print ('not found 5')

# continue
print('\n Continue')
for num in nums:
  if num == 2:
    continue;  #skips the loop at matched condition
  print(num)

for i in range(1,11):
  print(i)


print('\n while loop')
x=1

while x<=10:
  print (x)
  x+=1