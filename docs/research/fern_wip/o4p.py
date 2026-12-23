import o4n; from o4n import *
ON=dict(C); C.clear()
C['00d151c8']=[(l,s.replace('00d140f0','00d151c8')) for l,s in ON['00d140f0'] if l=='03']
CH='struct B0 { virtual ~B0() {} };\nstruct RO : B0 { u16 size; s16 refs; RO() : refs(1) {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 40); } };\n'
b='Hk<void*>& b = c; for (int i = 0; i < b.n; i++) fn_00c922e8(b[i]);'
def two(m1,m2): return W+TL+RR+HK1+CH+'struct A1 { virtual void q(); virtual ~A1() {} };\nstruct E56 { int z[14]; };\nstruct M : RO, A1 { int z[%d]; '
C['00dde958']=[]
for i,(z0,h) in enumerate((('int z[2]; ','struct X : RO { int z[2]; virtual ~X() {} };\nstruct M : X, A1 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };\n'),('','struct X : RO { int z[2]; };\nstruct M : X, A1 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };\n'),('','struct X : RO { int z[2]; };\nstruct X2 : X, A1 { virtual ~X2() {} };\nstruct M : X2 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };\n'),('','struct X : RO { int z[2]; };\nstruct A0 { virtual ~A0() {} };\nstruct A2 : A0 { virtual void q(); };\nstruct X2 : X, A2 { virtual ~X2() {} };\nstruct M : X2 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };\n'),('','struct X : RO { int z[2]; };\nstruct X2 : X, A1 { virtual ~X2() {} };\nstruct X3 : X2 { virtual ~X3() {} };\nstruct M : X3 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };\n'))):
  for v in ('struct A1 { virtual void q(); virtual ~A1() {} };','struct A1 { virtual void q(); virtual void r(); };'):
    C['00dde958'].append((f'{i}{v[-5:]}',W+TL+RR+HK1+v+CH+'\nstruct E56 { int z[14]; };\n'+h+'struct T : M { Hk<void*> c; virtual ~T(); };\nT::~T() { '+b+' }\n// as ._ZN1TD0Ev 00dde958\n'))
s=ON['00f29e60'][0][1]
C['00f29e60']=[(l,t) for l,t in (('a',s.replace('T::~T() {','T::~T() { T* t = this;').replace('Hk<void*>& y = b;','Hk<void*>& y = t->b;')),('b',s.replace('Hk<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]);','rel(b);').replace('struct B {','static inline void rel(Hk<void*>& y) { for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]); }\nstruct B {')),
 ('c',s.replace('template <class T> struct Hk {','template <class T> struct Hk { void rel() { for (int i = 0; i < n; i++) fn_00c922e8(d[i]); }').replace('Hk<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]);','b.rel();')),
 ('d',s.replace('Hk<F8> c; Hk<void*> b; virtual ~T(); };\nT::~T() { Hk<E>& x = a;','Hk<F8> c; struct HH : Hk<void*> { ~HH() { for (int i = 0; i < n; i++) fn_00c922e8(d[i]); } } b; virtual ~T(); };\nT::~T() { Hk<E>& x = a;').replace('Hk<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]);',''))
 ,('e',s.replace('Hk<E> a; Hk<F8> c; Hk<void*> b;','struct AA : Hk<E> { void rm() { for (int i = 0; i < n; i++) d[i].rm(); } } a; Hk<F8> c; struct HH : Hk<void*> { ~HH() { for (int i = 0; i < n; i++) fn_00c922e8(d[i]); } } b;').replace('Hk<E>& x = a; for (int i = 0; i < x.n; i++) if (x[i].p) fn_00c922e8(x[i].p);','a.rm();').replace('Hk<void*>& y = b; for (int i = 0; i < y.n; i++) fn_00c922e8(y[i]);',''))) ]
C['00f2dde8']=[(l+k,s.replace('return -7;','return 0;').replace('k == c && k != 0',c)) for l,s in OL['00f2dde8'] for k,c in (('a','k == c && k != 0'),('b','k == c && k'),('c','c == k && c != 0'))]
C['00f2dde8']+=[(l+'z',s.replace('u8* y; if (*h == 2) y = h + 32; else if (*h == 4) y = h + 48; else return BAD;','u8* y = h; switch (*h) { case 2: y += 32; break; case 4: y += 48; break; default: return BAD; }')) for l,s in C['00f2dde8'][:3]]
s=ON['00f8b6d0'][0][1]; i=s.index('t->n++;') if 't->n++;' in s else s.index('int n = ++t->n;'); j=s.index('return t->d[t->n - 1]')
pre=s[:i]
C['00f8b6d0']=[(k,pre.replace('struct T {','static inline ND* mk(ND* x) { ND* p = tls_00bdd1b0_0.f_0->f.get(); p->nx = x; return p; }\nstruct T {')+x+s[j:]) for k,x in (('a','t->n++; t->d[t->n - 1] = mk(x); '),('b','t->d[++t->n - 1] = mk(x); '),('c','t->d[t->n++] = mk(x); '),('d','int n = t->n + 1; t->n = n; t->d[n - 1] = mk(x); '),('e','t->n = t->n + 1; ND*& q = t->d[t->n - 1]; q = mk(x); '))]
C['00f8b6d0']+=[(l+'w',t.replace('FL f; };','FL f; void* al() { return f.get(); } };').replace('f_0->f.get()','f_0->al()')) for l,t in C['00f8b6d0']]
s=OM['00af79bc'][0][1]; s1=OM['00af79bc'][2][1]
C['00af79bc']=[(l,t) for l,t in (('a',s.replace('R* r = q->r ? q->r : t->p->r;','R* r; if (q->r) r = q->r; else r = t->p->r;')),('b',s.replace('R* r = q->r ? q->r : t->p->r;','R* r; if (!q->r) r = t->p->r; else r = q->r;')),('c',s.replace('struct Q { int a, b, c; R* r; };','struct Q { int a, b, c; R* r; bool has() const { return a != 0; } };').replace('if (!q->a)','if (!q->has())')),('d',s.replace('struct Q { int a, b, c; R* r; };','struct Q { int a, b, c; R* r; bool has() const { return r != 0; } };').replace('q->r ?','q->has() ?')),('e',s.replace('return stub_00af6fc8(t, x, x->t[j], q);','{ return stub_00af6fc8(t, x, x->t[j], q); }').replace('return 0;','else return 0;')),('f',s1))]
s=C['00f29e60'];C['00f29e60']=s+[(l+'2',t.replace('struct B { virtual ~B() {} int z; };\nstruct T : B {','struct B0 { virtual ~B0() {} };\nstruct B : B0 { int z; };\nstruct T : B {')) for l,t in s]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,30)
    except Exception as e: print(a,'EXC',str(e)[:200])
