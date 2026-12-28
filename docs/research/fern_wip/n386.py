import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=open(S+'/w24c.cpp').read(); x='_00bafa54'; J=[(b,('base',))]
def v(n,*ab):
  t=b
  for u,w in ab:
    if u not in t: print('no',n,u); return
    t=t.replace(u,w)
  J.append((t,(n,)))
L='for (int i = 0; i < 2; ++i) ;'
lk='{ Lk_00bafa54 k(2); if (0 <= g_0141e3b8) { ++g_0141e3b8; d = false; } else { g_0141e3b8 = 1; d = true; } }'
v('tern',(lk,'{ Lk_00bafa54 k(2); if (0 <= g_0141e3b8) ++g_0141e3b8, d = false; else g_0141e3b8 = 1, d = true; }'))
v('noelse',(lk,'d = false; { Lk_00bafa54 k(2); if (g_0141e3b8 < 0) { g_0141e3b8 = 1; d = true; } else ++g_0141e3b8; }'))
v('ret',(lk+' if (d) {','{ Lk_00bafa54 k(2); if (0 <= g_0141e3b8) { ++g_0141e3b8; return; } g_0141e3b8 = 1; } {'))
v('fn',(lk,'d = first();'),('W%s::W%s() {'%(x,x),'static inline bool first() { bool d; '+lk+' return d; }\nW%s::W%s() {'%(x,x)))
v('int',('bool d;','int d;'),('d = false','d = 0'),('d = true','d = 1'))
v('ifne',('if (d) {','if (d != false) {')); v('wh',('if (d) {','while (d) { d = false;')); v('do',('if (d) {','if (d) do {'),('clog%s.tie(&cout%s); }'%(x,x),'clog%s.tie(&cout%s); } while (0);'%(x,x)))
v('sw',('if (d) {','switch (d) case true: {'))
v('retd',('if (d) {','if (!d) return; {'))
v('newnull',('inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }','inline void* operator new(__SIZE_TYPE__, void* p) { return p; }'))
for i,(p,q) in enumerate((('fin','Fb'),('fout','Fb'),('cin','In'),('cout','Os'),('ferr','Fb'),('cerr','Os'),('clog','Os'))):
  v('par%s'%p,('new (&%s%s) '%(p,x),L+' new (&%s%s) '%(p,x)))
v('q1',('new (&fin%s) '%x,'Fb%s<char>* z = &fin%s; new (z) '%(x,x)))
v('q2',('if (0 <= g_0141e3b8)','if (g_0141e3b8 >= 0)')); v('q3',('g_0141e3b8 = 1; d','++g_0141e3b8, ++g_0141e3b8; d'))
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:300] if q[0]>9000 else '') for q in R])
