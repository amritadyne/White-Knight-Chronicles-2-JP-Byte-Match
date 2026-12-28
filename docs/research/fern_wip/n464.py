import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n463 import *
J2=[]
eqs={'m':'int operator==(const K& o) const { return a == o.a && b == o.b; }','b':'bool operator==(const K& o) const { return a == o.a && b == o.b; }','i':'bool operator==(const K& o) const { if (a != o.a) return false; return b == o.b; }','r':'bool eq(const K& o) const { return a == o.a && b == o.b; }'}
for i,x in enumerate(B):
  for k,e in eqs.items():
    t=P.replace('%s',x).replace('@O',e)
    if k=='r': t=t.replace('e[i].a == k.a && e[i].b == k.b','k.eq(e[i])')
    else: 
      J2.append((t.replace('e[i].a == k.a && e[i].b == k.b','k == e[i]'),'%d%sR'%(i,k)))
      t=t.replace('e[i].a == k.a && e[i].b == k.b','e[i] == k')
    J2.append((t,'%d%s'%(i,k)))
r=run('01021080','_ZN2Ls3addEiiRK1K',J2,HK); print([(z[0],J2[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:14]); open(S+'/w66.cpp','w').write(J2[r[0][2]][0])
