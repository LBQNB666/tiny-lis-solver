from os import chdir,listdir
from bisect import*
chdir('/input');f=listdir()[0];a=[*map(int,open(f).read().split())];i=1;o=[]
while i<len(a):
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n;o+=len(d),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))