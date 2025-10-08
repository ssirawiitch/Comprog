x=input()

a=x[3:32:7]
b=x[7:32:5] 

c=int(a)+int(b)+10000

c=str(c)[-4:-1]
digit_sum=int(c[0])+int(c[1])+int(c[2])   #start at 0 not 1
ones=digit_sum%10

ref=['A',"B",'C','D','E','F','G','H','I','J']
print(c+ref[ones])