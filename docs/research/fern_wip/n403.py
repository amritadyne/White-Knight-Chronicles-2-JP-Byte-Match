import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
for lab,f,x,ad,sy in (('n','w35n.cpp','_00bafa54','00baf4d4','_ZN10W_00bafa54C2Ev'),('w','w35w.cpp','_00bb41b4','00bb46bc','_ZN10W_00bb41b4C2Ev')):
  b=open(S+'/'+f).read(); J=[(b,'base')]
  def v(n,*ab):
    t=b
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x)
      if u not in t: print('no',n,u); return
      t=t.replace(u,w)
    J.append((t,n))
  W='inline void* operator new(__SIZE_TYPE__ n, const Nt@&) throw() { return fn_00bb3234(n); }'
  N='new (*(Nt@*)0) Lc@'
  v('nt',('fn_00bb3234(__SIZE_TYPE__) throw();','fn_00bb3234(__SIZE_TYPE__);'))
  v('nt2',('fn_00bb3234(__SIZE_TYPE__) throw();','fn_00bb3234(__SIZE_TYPE__);'),(W,W.replace('throw() ','')))
  v('cond',(N,'mk@(fn_00bb3234(4))'),('template <class E> struct Sb@ {','static inline Lc@* mk@(void* p) { return p ? new (p) Lc@ : 0; }\ntemplate <class E> struct Sb@ {'),('fn_00bb3234(__SIZE_TYPE__) throw();','fn_00bb3234(__SIZE_TYPE__);'))
  v('cond2',(N,'mk@()'),('template <class E> struct Sb@ {','static inline Lc@* mk@() { void* p = fn_00bb3234(4); if (p == 0) return 0; return new (p) Lc@; }\ntemplate <class E> struct Sb@ {'))
  v('cond3',(N,'mk@()'),('template <class E> struct Sb@ {','static inline Lc@* mk@() { void* p = fn_00bb3234(4); if (p == 0) return 0; return new (p) Lc@; }\ntemplate <class E> struct Sb@ {'),('fn_00bb3234(__SIZE_TYPE__) throw();','fn_00bb3234(__SIZE_TYPE__);'))
  v('trycatch',(N,'mk@()'),('template <class E> struct Sb@ {','static inline Lc@* mk@() { Lc@* p = new (*(Nt@*)0) Lc@; return p; }\ntemplate <class E> struct Sb@ {'))
  v('lock',('extern "C" { void fn_00b97664(int); void fn_00b975e8(int);','extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int) throw();'))
  v('lk2',('extern "C" { void fn_00b97664(int); void fn_00b975e8(int);','extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int);'))
  v('mxd',('~Mx@() __asm__','~Mx@() throw() __asm__'))
  v('pd',('void operator delete(void*, void*) throw() __asm__','void operator delete(void*, void*) __asm__'))
  v('fc',('int fn_00b9020c(void*);','int fn_00b9020c(void*) throw();'))
  R=run(ad,sy,J,['-O2']); print(lab,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R])
