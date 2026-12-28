import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
b=mk(INI[0]); J=[(b,('base',))]
def v(n,*ab):
  t=b
  for x,y in ab:
    assert x in t,(n,x); t=t.replace(x,y)
  J.append((t,(n,)))
x='_00bafa54'
v('files',('extern Fi%s g_01435080[3];'%x,'extern Fi%s g_01435080, g_014350e8, g_01435150;'%x),('&g_01435080[0]','&g_01435080'),('&g_01435080[1]','&g_014350e8'),('&g_01435080[2]','&g_01435150'))
v('early',('if (d) { new','if (!d) return; { new'))
v('loop',('clog%s.tie(&cout%s); }'%(x,x),'clog%s.tie(&cout%s); } for (int i = 0; i < 2; ++i) ;'%(x,x)))
v('d0',('bool d; {','bool d = false; {'),(' d = false; }',' }'))
v('sizet',('inline void* operator new(__SIZE_TYPE__, void* p) throw()','inline void* operator new(__SIZE_TYPE__, void* p)'))
v('pdel',('void operator delete(void*, void*) throw()','void operator delete(void*, void*)'))
v('mxd',('~Mx%s() __asm__'%x,'~Mx%s() throw() __asm__'%x))
v('mxc',(' Mx%s() __asm__'%x,' Mx%s() throw() __asm__'%x))
v('ibd',('virtual ~Ib%s() __asm__'%x,'virtual ~Ib%s() throw() __asm__'%x))
v('order',('w == 1; wr = false; Sb%s<E>::init();'%x,'w == 1; Sb%s<E>::init(); wr = false;'%x))
v('st',('fi = f; st = sti; cvt = 0;','fi = f; cvt = 0; st = sti;'))
v('lk',('Lk%s k(2); if (0'%x,'Lk%s k(2); if (0'%x))
v('sb0',('Sb%s() : loc(new (*(Nt%s*)0) Lc%s) { init(); }'%(x,x,x),'Sb%s() { loc = new (*(Nt%s*)0) Lc%s; init(); }'%(x,x,x)))
v('ints',('new (*(Nt%s*)0) Lc%s'%(x,x),'mklc%s()'%x),('template <class E> struct Sb%s {'%x,'static inline Lc%s* mklc%s() { return new (*(Nt%s*)0) Lc%s; }\ntemplate <class E> struct Sb%s {'%(x,x,x,x,x)))
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:300] if q[0]>9000 else '') for q in R]); open(S+'/w25.cpp','w').write(J[R[0][2]][0])
