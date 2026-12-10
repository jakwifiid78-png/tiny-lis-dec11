from bisect import bisect_left as c
from glob import*
p=glob("/input/*")[0];m=map(int,open(p).read().split());r=[]
for _ in[0]*next(m):
 e=[]
 for x in[next(m)for _ in[0]*next(m)]:i=c(e,x);e[i:i+1]=x,
 r+=len(e),
open("/output/"+p[7:-2]+"out","w").write("\n".join(map(str,r)))
