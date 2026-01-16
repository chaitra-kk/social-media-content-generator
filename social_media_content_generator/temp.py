n=int(input())
arr=list(map(int,input().split()))
largest=arr[0]
for x in arr:
    if x>10:
        x=largest
print(largest)