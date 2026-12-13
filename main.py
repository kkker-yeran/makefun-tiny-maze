import sys,os,glob
from collections import deque as Q
def f(s):
 a=s.splitlines();i=1;o=[]
 for _ in range(int(a[0])):
  r,c=map(int,a[i].split());i+=1;g=a[i:i+r];i+=r;S=E=0
  for x in range(r):
   for y in range(c):
    if g[x][y]=='S':S=x,y
    if g[x][y]=='E':E=x,y
  d={S:0};q=Q([S]);v=-1
  while q and v<0:
   x,y=q.popleft()
   for dx,dy in(1,0),(-1,0),(0,1),(0,-1):
    n=x+dx,y+dy
    if r>n[0]>=0<=n[1]<c and n not in d and g[n[0]][n[1]]!='#':
     d[n]=d[x,y]+1
     if n==E:v=d[n]
     q.append(n)
  o.append(str(v))
 return o
I=sys.argv[1]if len(sys.argv)>1 else'/input'
O=sys.argv[2]if len(sys.argv)>2 else'/output'
F=sorted(glob.glob(os.path.join(I,'*.in')))
if F:
 os.makedirs(O,exist_ok=1)
 for p in F:
  q=os.path.join(O,os.path.basename(p)[:-3]+'.out')
  open(q,'w').write('\n'.join(f(open(p).read()))+'\n');os.chmod(q,0o644)
else:print('\n'.join(f(sys.stdin.read())))
