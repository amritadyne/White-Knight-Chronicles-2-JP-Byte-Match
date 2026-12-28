import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w24c.cpp').read(); J=[]; x='_00bafa54'
i=b.index('W%s::W%s() {'%(x,x)); H,T=b[:i],b[i:]
P=[m.end() for m in re.finditer(r';(?= )|\}(?= )',T)]
LP=' for (int i = 0; i < 2; ++i) ;'
for p in P: 
  if T[p:p+3]!=' if' or 1: J.append((H+T[:p]+LP+T[p:],('T',T[p-14:p])))
K=[('Lc%s) { init(); }'%x,'Lc%s) { init();@ }'%x),('{ ini(f, 0); }','{ ini(f, 0);@ }'),('Lc%s) { init(); }'%x,'Lc%s) {@ init(); }'%x),('{ ini(f, 0); }','{@ ini(f, 0); }'),('ch(0) { init(s, x); }','ch(0) { init(s, x);@ }'),('Os%s(Sb%s<E>* s, bool x) { init(s, x); }'%(x,x),'Os%s(Sb%s<E>* s, bool x) { init(s, x);@ }'%(x,x)),('ch(0) { init(s, x); }','ch(0) {@ init(s, x); }'),('Os%s(Sb%s<E>* s, bool x) { init(s, x); }'%(x,x),'Os%s(Sb%s<E>* s, bool x) {@ init(s, x); }'%(x,x)),('fn_00b97664(k); }','fn_00b97664(k);@ }'),('fn_00b975e8(k); }','fn_00b975e8(k);@ }')]
K+=[('if (f != 0) {','@ if (f != 0) {'),('fi = f; st = sti;','@ fi = f; st = sti;'),('st = sti; cvt = 0;','st = sti; cvt = 0;@'),('setg(0, 0, 0); }','setg(0, 0, 0);@ }'),('sb = &f->b; }','sb = &f->b;@ }'),('if (d) {','if (d) {@'),('if (d) {','@ if (d) {'),('{ Lk_00bafa54 k(2); if (0','{ Lk_00bafa54 k(2);@ if (0'),('new (&fin_00bafa54)','{@ } new (&fin_00bafa54)'),('new (&fout_00bafa54)','{@@ } new (&fout_00bafa54)'),('new (&fin_00bafa54)','{@@ } new (&fin_00bafa54)')]
for n,(a,c) in enumerate(K): 
  if a not in b: print('no',a); continue; 0
  J.append((b.replace(a,c.replace('@',LP)),('K',n)))
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:300] if q[0]>9000 else '') for q in R]); open(S+'/w26.cpp','w').write(J[R[0][2]][0])
