import i3; from i3 import *
import fam, itertools
o2=dict(i2.o); o=dict(F); F.clear()
for x in ('00b6c434','00b6c528'):
    s=[s for l,s in o[x] if l=='8'][0]
    F[x]=[(''.join(p),s.replace('a = 0; b = 0; c = 0; d = 0;',' '.join(c+' = 0;' for c in p))) for p in itertools.permutations('abcd')]
    F[x]+=[(l+'i',s.replace('y(k), a(0), b(0), c(0), d(0) {}','')) for l,s in []]
for x in ('00aefa9c','00aefb8c'):
    s=o2[x][0][1]
    for c in ('fn_00aef75c','fn_00aef484'):
        t=s.replace('void fn_00aecf9c(void*, void*);','').replace('void fn_00aef75c(void*); void fn_00aef484(void*);','').replace('fn_00aef75c(this)',c+'(this)').replace('fn_00aef484(this)',c+'(this)')
        t=t.replace('extern "C" {  ',nt('void','fn_00aecf9c','void*, void*')+nt('void',c,'void*')+'extern "C" { ',1)
        F.setdefault(x,[]).append((c[-3:],t))
MK='''extern "C" { extern void* gv; void fn_00b7e554(void*, void**, void*, u8); void fn_00b895d8(void*, void*, void*); void fn_00b7ae68(void*, void**, void*, void*); void fn_00b7e1f8(void*, void**, void*); void fn_00b7fb54(void*, void**, void*, void*); }
struct L1 : stub_C { int z; virtual ~L1() {} };
struct LB : L1 { %s virtual ~LB() {} };
struct T : LB { void* a; %s T(%s) %s virtual ~T(); };
'''
x='00b5a53c'
for i,(ct,b) in enumerate((('{ a = 0; }','T* t = new T; u8 m = s ? s[3] : 0; fn_00b7e554(gv, &t->a, y, m); fn_00b895d8(t->a, x, y); return t;'),(': a(0) {}','T* t = new T; fn_00b7e554(gv, &t->a, y, s ? s[3] : 0); fn_00b895d8(t->a, x, y); return t;'),(': a(0) {}','T* t = new T; u8 m = 0; if (s) m = s[3]; fn_00b7e554(gv, &t->a, y, m); fn_00b895d8(t->a, x, y); return t;'))):
    for lv in (0,1):
        h=MK%('','','',ct)
        if lv: h=h.replace('struct LB : L1 {  virtual ~LB() {} };\n','').replace('T : LB','T : L1')
        F.setdefault(x,[]).append(('%d%d'%(i,lv),W+PF+h+'T* f(void*, void* x, void* y, const u8* s) { '+b+' }\n// as ._Z1fPvS_S_PKh '+x+'\n'))
x='00b5a434'
for n,fd,ct in (('x','void* b;',': a(0) {}'),):
  for lv in (0,1):
   for k,b in enumerate(('void* g = gv; T* t = new T; fn_00b7ae68(g, &t->a, x, y); fn_00b7e1f8(g, &t->b, t->a); return t;',)):
    h=MK%('Bf q;',fd,'',ct); h=h.replace('LB : L1 { Bf q;','LB : L1, Bf {')
    h2=h.replace('LB : L1, Bf {','LB : LC_, Bf {').replace('struct LB','struct LC_ : L1 { virtual ~LC_() {} };\nstruct LB')
    h3=h.replace('struct T : LB {','struct LD_ : LB { virtual ~LD_() {} };\nstruct T : LD_ {')
    h4=h.replace('L1 : stub_C { int z; virtual ~L1() {} };','L1 : stub_C { int z; };').replace('LB : L1, Bf {','LB : L1, Bf {')
    for m,hh in enumerate((h,h2,h3,h4)):
        if lv==0: F.setdefault(x,[]).append(('%d%d'%(m,k),W+PF+hh+'T* f(void*, void* x, void* y) { '+b+' }\n// as ._Z1fPvS_S_ '+x+'\n'))
        if lv==0: F.setdefault('00b5a9e0',[]).append(('%d%d'%(m,k),W+PF+hh.replace('void* b;','')+'T* f(void*, void* x, void* y) { T* t = new T; fn_00b7fb54(gv, &t->a, x, y); return t; }\n// as ._Z1fPvS_S_ 00b5a9e0\n'))
ad('00b0bc8c','._Z1fP1Ttttt','struct E { u16 a, b, c, d; E(u16 x, u16 y, u16 z, u16 w) : a(x), b(y), c(z), d(w) {} };\nstruct T { int z[3]; Ar<E> a; };\nvoid f(T* t, u16 a, u16 b, u16 c, u16 d) { t->a.push(E(a, b, c, d)); }',p=PL2+OPD)
VR='struct R { %s virtual void rd(void*, int); };\n'%' '.join('virtual void v%d();'%i for i in range(16))
ad('00b149d8','._Z1fPvP1RP1T',VR+'struct E { u16 a; u32 b, c; E(u16 x, u32 y, u32 z) : a(x), b(y), c(z) {} };\nstruct T { int z[13]; Ar<E> a; };\nvoid f(void*, R* r, T* t) { u16 a, b; u32 c, d; r->rd(&a, 2); r->rd(&b, 2); r->rd(&c, 4); r->rd(&d, 4); if (d) t->a.push(E(a, c, d)); }',p=PL2+OPD)
for x,ob in (('00aec1b4',0),):
  for k,b in enumerate(('for (Op* i = t->a.d, *e = t->a.d + t->a.n; i != e; i++) i->p->set(0); t->a.clr(); if (t->o) t->o->v2(t);','Op* e = t->a.d + t->a.n; for (Op* i = t->a.d; i != e; ++i) i->p->set(0); t->a.clr(); if (t->o) t->o->v2(t);','for (Op* i = t->a.bg(); i != t->a.en(); ++i) i->p->set(0); t->a.clr(); if (t->o) t->o->v2(t);')):
    F.setdefault(x,[]).append((str(k),W+PL2+OPD.replace('void clr() {','T* bg() { return d; } T* en() { return d + n; } void clr() {',1)+'extern "C" void fn_00aeba40(void*, void*);\nstruct T;\nstruct N { virtual void v0(); virtual void v1(); virtual void v2(T*); virtual void v3(); virtual void v4(Rx*); };\nstruct Rx { int z[2]; N* o; int y[4]; u32 n; void** c; void set(N* q) { o = q; for (u32 i = 0; i < n; i++) { if (o) o->v4(this); fn_00aeba40(c[i], q); } } };\nstruct T { int z[2]; N* o; int y[3]; Ar<Op> a; };\nvoid f(T* t) { '+b+' }\n// as ._Z1fP1T '+x+'\n'))
if __name__=='__main__': main()
