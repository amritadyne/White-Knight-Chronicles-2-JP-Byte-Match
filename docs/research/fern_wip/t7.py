import t6; from t6 import *
b=dict(F['00b19ab0'])['a']; F.clear()
G='fn_00c6eb6c(&m->a, Op((Rx*)o));'; assert G in b
K2='Rx* w = fn_00b172ac(t, r); Op q(w); if (w) fn_00c6ed08(&o->a40, q);'
add('a',b.replace(G,'{ Op w((Rx*)o); fn_00c6eb6c(&m->a, w); }'))
add('b',b.replace(G,'ps(m, o);').replace('void f(void* t','static inline void ps(Mm* m, Ob* o) { fn_00c6eb6c(&m->a, Op((Rx*)o)); }\nvoid f(void* t'))
add('c',b.replace(G,'ps(m, (Rx*)o);').replace('void f(void* t','static inline void ps(Mm* m, Rx* o) { Op w(o); fn_00c6eb6c(&m->a, w); }\nvoid f(void* t'))
add('d',b.replace(K2,'ad(o, fn_00b172ac(t, r));').replace('void f(void* t','static inline void ad(Ob* o, Rx* w) { Op q(w); if (w) fn_00c6ed08(&o->a40, q); }\nvoid f(void* t'))
add('e',b.replace(K2,'ad(o, fn_00b172ac(t, r));').replace('void f(void* t','static inline void ad(Ob* o, Rx* w) { Op q(w); if (w) fn_00c6ed08(&o->a40, q); }\nvoid f(void* t').replace(G,'{ Op w((Rx*)o); fn_00c6eb6c(&m->a, w); }'))
add('f',b.replace(K2,'Rx* w = fn_00b172ac(t, r); { Op q(w); if (w) fn_00c6ed08(&o->a40, q); }').replace(G,'Op w2((Rx*)o); fn_00c6eb6c(&m->a, w2);') )
# 00b16784
TB='extern const u32 tb_00b16784[8];\n'
H='struct Fc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void* v5(const void*, u32, const u32*); };\nstruct T { Fc* fc; int y[2]; u32 f12; };\nstruct O { char x[48]; int l; };\n'+nt('int','fn_00b15e24','const char*')+TB+'extern "C" { void fn_00c6e4fc(void*, const Op&); void fn_00b0bc8c(void*, u16, u8, u8, u16); void fn_00b0ade8(void*, u32, u32); void fn_00b0b53c(void*, void*); }\n'
R=RD.replace('virtual int v10();','virtual u32 v10();').replace('virtual int kd();','virtual u32 kd();').replace('virtual int v16();','virtual int v16(void*, int); u32 g4() { u32 v; v16(&v, 4); return v; } u8 g1() { u8 v; v16(&v, 1); return v; }').replace('virtual int v17(); };','virtual int v17(); virtual const void* v18(u32); };')
QQ='struct Q0 : stub_C { Q0() {} virtual ~Q0(); };\nstruct Q : Q0 { u32 f8; Ar<int> a; u32 f24, f28; Q() : f8(0), f24(0), f28(0) {} virtual ~Q(); };\n'
for q in (0,1):
 for i,lpn in enumerate(('u16 k; u8 ty; u32 m = 0; r->v16(&k, 2); r->v16(&ty, 1); u8 n = r->g1(); if (ty <= 7) m = tb_00b16784[ty];','u16 k; u8 ty; r->v16(&k, 2); r->v16(&ty, 1); u8 n = r->g1(); u32 m = 0; if (ty <= 7) m = tb_00b16784[ty];','u16 k; u8 ty; r->v16(&k, 2); r->v16(&ty, 1); u8 n = r->g1(); u32 m = ty <= 7 ? tb_00b16784[ty] : 0;')):
  for j,ca in enumerate(('fn_00b0bc8c(q, k, ty, n, off); off += m * n;',)):
   for k_,(z,e) in enumerate((('if (b == 0) { fn_00b15e24("x"); return; }',''),('if (b != 0) {','} else fn_00b15e24("x");'))):
    qq=QQ if q else QQ.replace('Q0 : stub_C { Q0() {} virtual ~Q0(); };\nstruct Q : Q0','Q : stub_C')
    F.setdefault('00b16784',[]).append(('%d%d%d%d'%(q,i,j,k_),W+P4+R+H+qq+'void f(T* t, Rd* r, O* o) { u32 a = r->g4(); u32 b; r->v16(&b, 4); %s Q* q = new Q; u32 off = 0; for (u32 i = 0; i < b; i++) { %s %s } fn_00b0ade8(q, a, off); %s fn_00c6e4fc(&o->l, Op((Rx*)q)); %s }\n// as ._Z1fP1TP2RdP1O 00b16784\n'%(z,lpn,ca,lp('case 14: { u32 n = r->v10(); const void* p = r->v18(n); u32 z = t->f12; fn_00b0b53c(q, t->fc->v5(p, n, &z)); break; }'),e)))
if __name__=='__main__': main()
