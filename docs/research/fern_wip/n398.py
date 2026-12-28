import sys,random,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
x,f,ad,sy,lab=(('_00bafa54','w24b.cpp','00baf4d4','_ZN10W_00bafa54C2Ev','n'),('_00bb41b4','w27.cpp','00bb46bc','_ZN10W_00bb41b4C2Ev','w'))[int(sys.argv[1])]
t=open(S+'/'+f).read(); B='Lc@) { init(); }'.replace('@',x); assert B in t
b=t.replace(B,B.replace('init();','init(); setp(0, 0); setg(0, 0, 0);')); open(S+'/w30%s.cpp'%lab,'w').write(b)
L=' for (int i = 0; i < 2; ++i) ;'
K=[('Lc@) { init();','Lc@) {% init();'),('setg(0, 0, 0); }\n','setg(0, 0, 0);% }\n'),('ch(0) { init(s, x);','ch(0) {% init(s, x);'),('x); }','x);% }'),('Os@(Sb@<E>* s, bool x) {','Os@(Sb@<E>* s, bool x) {%'),('g_01435080[0]);','g_01435080[0]);%'),('g_01435080[1]);','g_01435080[1]);%'),('g_01435080[2]);','g_01435080[2]);%'),('if (d) {','if (d) {%'),('d = true; } }','d = true; } }%'),('= 1; d','= 1;% d'),('{ ini(f, 0); }','{ ini(f, 0);% }'),('{ ini(f, 0); }','{% ini(f, 0); }'),('cvt = 0; }','cvt = 0;% }'),('cin@.tie(&cout@);','cin@.tie(&cout@);%'),('cerr@.tie(&cout@);','cerr@.tie(&cout@);%'),('cerr@.setf(2);','cerr@.setf(2);%')]
K=[(u.replace('@',x),w.replace('@',x).replace('%',L)) for u,w in K]; print([k[0] for k in K if k[0] not in b])
K=[k for k in K if k[0] in b]; J=[(b,())]
def ap(ix):
  t=b
  for i in ix:
    if K[i][0] in t: t=t.replace(*K[i])
  return t
for r in (1,2): J+=[(ap(c),c) for c in itertools.combinations(range(len(K)),r)]
if __name__=='__main__':
  R=run(ad,sy,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R][:14]); open(S+'/w31%s.cpp'%lab,'w').write(J[R[0][2]][0])
