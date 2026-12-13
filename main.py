import os
e=os.getenv;I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(I)[0]
a=open(I+'/'+f).read().split();o='';i=1
for _ in[0]*int(a[0]):
 R,C=map(int,a[i:i+2]);W=C+1;g='#'*W+'#'.join(a[i+2:i+R+2])+'#'*W;i+=R+2
 s,t=map(g.find,'SE');d={s:0};q=[s]
 for p in q:
  for n in p-1,p+1,p-W,p+W:
   if n not in d and g[n]!='#':d[n]=d[p]+1;q+=n,
 o+=f'{d.get(t,-1)}\n'
open(O+'/'+f[:-2]+'out','w').write(o)
