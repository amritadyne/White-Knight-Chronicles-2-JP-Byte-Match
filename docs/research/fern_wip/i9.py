from fam import *; import fam, itertools
F.clear()
A=W+PL2+OPD
def cp(t,n,o,f): return ' E(const E& o) { %s* p = (%s*)this; %s }'%(t,t,' '.join('p[%d] = o.%s;'%(i,f[i]) for i in o))
for o in ((3,2,1,0),(0,3,2,1),(0,1,2,3),(3,1,2,0),(3,2,0,1)):
    l=''.join(map(str,o))
    F.setdefault('00b0bc8c',[]).append((l,A+'struct E { u16 a, b, c, d; E(u16 x, u16 y, u16 z, u16 w) : a(x), b(y), c(z), d(w) {}'+cp('u16',4,o,'abcd')+' };\nstruct T { int z[3]; Ar<E> a; };\nvoid f(T* t, u16 a, u16 b, u16 c, u16 d) { t->a.push(E(a, b, c, d)); }\n// as ._Z1fP1Ttttt 00b0bc8c\n'))
    for k,(cc,b) in enumerate(((cp('float',4,o,'abcd'),'out->push(v);'),(cp('float',4,o,'abcd'),'E e(v); out->push(e);'),('','E e = v; out->push(e);'))):
        F.setdefault('00b147d4',[]).append((l+str(k),A+'extern "C" { bool fn_00ae4d4c(void*, u16*, u16*, u16*); void fn_00ae4e2c(void*, u16); bool fn_00ae5020(void*, void*, int, u16, u16); }\nstruct E { float a, b, c, d; E() {}'+cc+' };\nvoid f(void*, void* s, Ar<E>* out) { u16 a, b, c; while (fn_00ae4d4c(s, &a, &b, &c)) { if (a == 26) { E v; if (fn_00ae5020(s, &v, 4, b, c)) { '+b+' } } else fn_00ae4e2c(s, c); } }\n// as ._Z1fPvS_P2ArI1EE 00b147d4\n'))
    FN='void f(Ar<E>* t, const E& e) { t->push(e); }\n// as ._Z1fP2ArI1EERKS0_ 00c6e3b8\n'
    H='#include <altivec.h>\ntypedef vector float V4;\n'
    F.setdefault('00c6e3b8',[]).append((l,A+H+'struct E { V4 a, b, c, d;'+cp('V4',4,o,'abcd')+' };\n'+FN))
    F['00c6e3b8'].append((l+'i',A+H+'typedef vector signed int V4i;\nstruct E { V4 a, b, c, d; E(const E& o) { V4i* p = (V4i*)this; const V4i* q = (const V4i*)&o; V4i x = q[0], y = q[1], z = q[2], w = q[3]; %s } };\n'%' '.join('p[%d] = %s;'%(i,'xyzw'[i]) for i in o)+FN))
    F['00c6e3b8'].append((l+'j',A+H+'struct E { V4 a, b, c, d; E(const E& o) { V4* p = (V4*)this; const V4* q = (const V4*)&o; V4 x = q[0], y = q[1], z = q[2], w = q[3]; %s } };\n'%' '.join('p[%d] = %s;'%(i,'xyzw'[i]) for i in o)+FN))
    F['00c6e3b8'].append((l+'k',A+H+'struct E { V4 a, b, c, d; E(const E& o) { u8* p = (u8*)this; const u8* q = (const u8*)&o; V4 x = *(V4*)q, y = *(V4*)(q + 16), z = *(V4*)(q + 32), w = *(V4*)(q + 48); %s } };\n'%' '.join('*(V4*)(p + %d) = %s;'%(i*16,'xyzw'[i]) for i in o)+FN))
VR='struct R { %s virtual void rd(void*, int); template <class T> void r(T& v) { rd(&v, sizeof(T)); } u16 g2() { u16 v; rd(&v, 2); return v; } u32 g4() { u32 v; rd(&v, 4); return v; } };\n'%' '.join('virtual void v%d();'%i for i in range(16))
for k,b in enumerate(('u16 a, b; u32 c, d; r->r(a); r->r(b); r->r(c); r->r(d); if (d) t->a.push(E(a, c, d));','u16 a = r->g2(); u16 b = r->g2(); u32 c = r->g4(); u32 d = r->g4(); if (d) t->a.push(E(a, c, d));','R& q = *r; u16 a, b; u32 c, d; q.r(a); q.r(b); q.r(c); q.r(d); if (d) t->a.push(E(a, c, d));')):
  for m,(ty,ex) in enumerate((('u32',''),('u32',' E(const E& o) { u32* p = (u32*)this; p[2] = o.c; p[1] = o.b; p[0] = o.a; }'),('u32',' E(const E& o) { u32* p = (u32*)this; p[1] = o.b; p[2] = o.c; p[0] = o.a; }'),('int',''))):
    F.setdefault('00b149d8',[]).append(('%d%d'%(k,m),A+VR+'struct E { %s a; u32 b, c; E(u32 x, u32 y, u32 z) : a(x), b(y), c(z) {}%s };\nstruct T { int z[13]; Ar<E> a; };\nvoid f(void*, R* r, T* t) { %s }\n// as ._Z1fPvP1RP1T 00b149d8\n'%(ty,ex,b)))
if __name__=='__main__': main()
