import sys,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
nb=open(S+'/w24b.cpp').read(); wb=open(S+'/w27.cpp').read(); JN=[];JW=[]
def v(n,*ab):
  for b,x,J in ((nb,'_00bafa54',JN),(wb,'_00bb41b4',JW)):
    t=b
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x)
      if u not in t: print('no',n,u); return
      t=t.replace(u,w)
    J.append((t,(n,)))
N='new (*(Nt@*)0) Lc@'; C='struct Lc@ { Lm@* p; Lc@()'
def cl(ops): return (C,'struct Lc@ { Lm@* p; '+ops+' Lc@()')
v('m1',(N,'new Lc@'),cl('static void* operator new(__SIZE_TYPE__ n) throw() { return fn_00bb3234(n); } static void operator delete(void*) {}'))
v('m2',(N,'new Lc@'),cl('static void* operator new(__SIZE_TYPE__ n) { return fn_00bb3234(n); } static void operator delete(void*) {}'))
v('m3',cl('static void* operator new(__SIZE_TYPE__ n, const Nt@&) throw() { return fn_00bb3234(n); } static void operator delete(void*, const Nt@&) {}'))
v('m4',cl('static void* operator new(__SIZE_TYPE__ n, const Nt@&) throw() { return fn_00bb3234(n); }'))
v('g1',('enum Un@','inline void operator delete(void*, const Nt@&) throw() {}\nenum Un@'))
v('g2',('enum Un@','inline void operator delete(void*, const Nt@&) {}\nenum Un@'))
v('pl',(N,'new (fn_00bb3234(sizeof(Lc@))) Lc@'))
v('pl2',(N,'new (fn_00bb3234(sizeof(Lc@))) Lc@'),('inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\nvoid operator delete(void*, void*) throw() __asm__("fn_00bada9c");','inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }'))
v('nofn',('inline void* operator new(__SIZE_TYPE__ n, const Nt@&) throw() { return fn_00bb3234(n); }','void* operator new(__SIZE_TYPE__ n, const Nt@&) throw() __asm__("fn_00bb3234");'))
v('mxt',('Mx@() __asm__("fn_00bb6b74"); ~Mx@() __asm__("fn_00bb6af4");','Mx@() { mi(); } ~Mx@() { md(); } void mi() __asm__("fn_00bb6b74"); void md() __asm__("fn_00bb6af4");'))
v('mxb',('template <class E> struct Sb@ {','template <class E> struct Sb@ : Mv@ {'))
v('ldc',('~Lc@() throw() {','~Lc@() {'))
v('dl',('virtual ~Sb@() { delete loc; }','virtual ~Sb@() throw() { delete loc; }'))
v('dl2',('virtual ~Fb@() { if (cl) close(); }','virtual ~Fb@() throw() { if (cl) close(); }'))
v('isd',('virtual ~Is@() {}','virtual ~Is@() throw() {}'))
v('ini_t',('__asm__("fn_01025564")','throw() __asm__("fn_01025564")')) 
for a,b,J,sy in (('nar',nb,JN,('00baf4d4','_ZN10W_00bafa54C2Ev')),('wide',wb,JW,('00bb46bc','_ZN10W_00bb41b4C2Ev'))):
  R=run(*sy,J,['-O2']); print(a,[(x[0],J[x[2]][1][0],x[1][:300] if x[0]>9000 else '') for x in R])
