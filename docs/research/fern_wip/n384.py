import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w24b.cpp').read(); J=[]; x='_00bafa54'
LP=' for (int i = 0; i < 2; ++i) ;'
M=[('ch(0) { init(s, x); }','ch(0) {@ init(s, x); }'),('Os%s(Sb%s<E>* s, bool x) { init(s, x); }'%(x,x),'Os%s(Sb%s<E>* s, bool x) {@ init(s, x); }'%(x,x)),('(&g_01435080[1]);','(&g_01435080[1]);@'),('(&g_01435080[2]);','(&g_01435080[2]);@'),('(&g_01435080[0]);','(&g_01435080[0]);@'),('new (&clog','@ new (&clog'),('g_0141e3b8 = 1;','g_0141e3b8 = 1;@')]
for q in range(1,1<<len(M)):
  t=b
  for i,(u,w) in enumerate(M):
    if q>>i&1: assert u in t; t=t.replace(u,w.replace('@',LP))
  J.append((t,(q,)))
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:300] if q[0]>9000 else '') for q in R][:16]); open(S+'/w25.cpp','w').write(J[R[0][2]][0])
