with open("/Users/bli/1205/input.txt") as file:
	array=[]
	for line in file.read().split('\n')[:-1]:
		if line[0]=='L':
			array.append(-int(line[1:]))
		else:
			array.append(int(line[1:]))		
dial=50
count=0
print(array)
for turn in array:
	i=abs(turn)
	while i>0:
		if dial%100==0:
			print('added')
			count+=1
		print(dial)
		dial+=turn/(abs(turn))
		i-=1
		print(dial)
print(count)
