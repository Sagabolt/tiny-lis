import bisect,glob
p,=glob.glob('/input/*');o=open('/output'+p[6:-2]+'out','w')
for l in[*open(p)][2::2]:
 t=[]
 for x in map(int,l.split()):i=bisect.bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=o)