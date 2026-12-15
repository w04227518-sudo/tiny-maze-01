import os
f=os.listdir('/input')[0];w=open('/output/'+f[:-2]+'out','w').write;a=open('/input/'+f).read().split()[1:]
while a:
 R,C=map(int,a[:2]);C+=1;g='#'*C+'#'.join(a[2:R+2])+'#'*C;a=a[R+2:];s,e=map(g.index,'SE');v=t={s};d=0
 while t and e not in t:
  t={x+k for x in t for k in(1,-1,C,-C)if g[x+k]>'#'}-v;v|=t;d+=1
 w(f'{d*(e in t)or-1}\n')