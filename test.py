n,d=map(int,input().split())
bing=list(map(int,input().split()))
price=list(map(int,input().split()))
pj=[]
for i in range(n):
    pj.append(price[i]/bing[i])
p=0
l=[]
for i in range(n):
    l.append((pj[i],bing[i],price[i]))
l.sort(key=lambda x:x[0])
for i in range(n-1,-1,-1):
    if d-l[i][1]>0:
        p+=l[i][2]
        d-=l[i][1]
    else:
        p+=l[i][0]*d
        break
print(p)
