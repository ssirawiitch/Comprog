x=input().split()
year=x[1][-2:]
file_name=x[0]

fr=open(file_name,"r")
answer=[]
for line in fr.readlines():
    if line[:2]==year:
        answer.append(float(line[11:]))
if len(answer)==0:
    print("No data")
else:
   sum=0
   for i in answer:
        sum+=i
   average=sum/len(answer)
   print(min(answer),max(answer),average)