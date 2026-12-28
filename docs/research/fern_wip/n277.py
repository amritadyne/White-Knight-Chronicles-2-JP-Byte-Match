import os,random; S=os.environ['S']; from kp import *
s=open(S+'/w1.cpp').read()
import re
i=s.index('void clear('); j=s.index(' }',s.index('setstate(int'))+2
# find the full setstate method text
m=re.search(r'void clear\(int s, bool r\) \{.*?\} void setstate\(int s, bool r = false\) \{.*?\} ',s); print(m.group(0))
t=s.replace(m.group(0),'')
J=[(s,0)]
J.append((t.replace('Sb_00bb3d74* rdbuf() const',m.group(0)+'Sb_00bb3d74* rdbuf() const'),1))
c,st=m.group(0).split(' void setstate'); st='void setstate'+st
J.append((s.replace(m.group(0),c+' ').replace('Sb_00bb3d74* rdbuf() const',st+'Sb_00bb3d74* rdbuf() const'),2))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/w2.cpp','w').write(J[R[0][2]][0])
