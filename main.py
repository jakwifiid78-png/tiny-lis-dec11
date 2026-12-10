from bisect import bisect_left as b
from glob import*
f=glob('/input/*')[0];a=map(int,open(f).read().split());o=[]
for _ in[0]*next(a):
 d=[]
 for x in[next(a)for _ in[0]*next(a)]:i=b(d,x);d[i:i+1]=x,
 o+=len(d),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(map(str,o)))
