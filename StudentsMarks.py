n=int(input("No of Students"))
marks=list(map(int ,input().split()))
#loop version
passing=[]
for m in marks:
    if m>=50:
        passing.append(m)
print(passing) 

#comprehensive
passing_comp=[m for m in marks if m>=50]
print(passing_comp)

avg=sum(marks)/len(marks)
print("Class Average",avg)

#loop version for above avg count
count=0
for m in marks:
    if m>avg:
        count+=1
print("Students above average",count)  

# comprehensive version
count=len([m for m in marks if m>avg])
print("COmprehensive Average ",count)