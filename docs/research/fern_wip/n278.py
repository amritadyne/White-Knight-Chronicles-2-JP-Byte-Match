import os,random,re; S=os.environ['S']; from kp import *
s=open(S+'/n275.py').read(); exec(s[:s.index('\nJ=[]\n')])
m=re.search(r'void clear\(int s, bool r\) \{.*?\} void setstate\(int s, bool r = false\) \{.*?\} ',W); ms=m.group(0) if m else None
W=W.replace(ms,'').replace('Sb_X* rdbuf() const',ms+'Sb_X* rdbuf() const')
CL=[('void clear(int s, bool r) { fn_00bae3b8(this, s, r); }',)*2,('void clear(int s, bool r) { fn_00bae3b8(this, s, r); }','void clear(int s, bool r) { fn_00bae3b8(this, sb == 0 ? s | 4 : s, r); }'),
('void clear(int s, bool r) { fn_00bae3b8(this, s, r); }','void clear(int s, bool r) { Ib_X::clear2(s, r); }')]
J=[]
for a in range(len(FL)):
 for f in range(4):
  for b in range(len(BB)):
    t=W.replace('@SET',ST[0]).replace('@FL',FL[a]).replace('@G',G[0][0]).replace('return (rdstate() & 6) != 0;',FAIL[f])+PRE+'W_X::~W_X() '+BB[b].replace('@F',F3)+'\n'
    for i in range(3): t=t.replace('@O%d'%i,G[0][1]%i)
    J.append((t.replace('_X','_00bb3d74'),(a,f,b)))
random.seed(int(os.environ.get('SD','1'))); random.shuffle(J); J=J[:360]
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:10],sorted({(x[0],J[x[2]][1][0]) for x in R})[:20]); open(S+'/w4.cpp','w').write(J[R[0][2]][0])
