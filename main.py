import sys,os,glob
def f(s):
 a=s.splitlines();i=1;o=[]
 for _ in range(int(a[0])):
  r,c=map(int,a[i].split());i+=1;g=a[i:i+r];i+=r;S=E=0
  for x,t in enumerate(g):
   if'S'in t:S=x,t.find('S')
   if'E'in t:E=x,t.find('E')
  d={S:0};q=[S];v=-1
  for x,y in q:
   for n in(x+1,y),(x-1,y),(x,y+1),(x,y-1):
    if r>n[0]>=0<=n[1]<c and n not in d and g[n[0]][n[1]]!='#':
     d[n]=d[x,y]+1
     if n==E:v=d[n]
     q.append(n)
  o.append(str(v))
 return'\n'.join(o)
A=sys.argv;I=A[1]if len(A)>1 else'/input';O=A[2]if len(A)>2 else'/output'
F=sorted(glob.glob(I+'/*.in'))
if F:
 os.makedirs(O,exist_ok=1)
 for p in F:
  q=O+'/'+p.split('/')[-1][:-3]+'.out'
  open(q,'w').write(f(open(p).read())+'\n');os.chmod(q,0o644)
else:print(f(sys.stdin.read()))
