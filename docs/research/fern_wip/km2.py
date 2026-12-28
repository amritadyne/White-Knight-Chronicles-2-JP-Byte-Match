from hv1 import *; import itertools
s=open(S+'/hp/km1.cpp').read(); init('00cc0ca4',s); J=[]
D='W& y = r.col(1); W& z = r.col(2); const W& b = m.b; const W& c = m.c; '; assert D in s
YZ=['r.col(%d)','(&r.a)[%d]','*(&r.a + %d)','((W*)&r)[%d]','rp[%d]','rp->col(%d)','*(W*)((char*)&r + 16 * %d)','r2.col(%d)']
Xx=['((UF&)r)','((UF*)rp)[0]','((UF&)r.col(0))','((UF&)r2)','((UF&)r2.a)','((UF&)r.a)']
Pm=['b y c z','y z b c','b c y z','z y b c']
for (a,y),(b,z),(c,x),(d,p) in itertools.product(enumerate(YZ),enumerate(YZ),enumerate(Xx),enumerate(Pm)):
  pre=''
  if 'rp->' in y+z: pre='M3* const rp = &r; '
  elif 'rp' in y+z+x: pre='W* const rp = &r.a; '
  if 'rp->' in y+z and ('rp[' in y+z+x or 'rp)' in x): continue
  if 'r2' in y+z+x: pre+='M3& r2 = r; '
  q={'y':'W& y = %s; '%(y%1),'z':'W& z = %s; '%(z%2),'b':'const W& b = m.b; ','c':'const W& c = m.c; '}
  J.append((s.replace(D,pre+''.join(q[k] for k in p.split())).replace('((UF&)r).',x+'.'),(a,b,c,d)))
print(len(J)); ev(J,out='hp/km2',top=6); raw(open(S+'/hp/km2.cpp').read(),n=0,m=50)
