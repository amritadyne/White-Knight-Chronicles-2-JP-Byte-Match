import nx1; from nx1 import *
F.clear()
for b in ('if (!o->v6()) return 0; u64 s, e; X','if (o->v6()) { u64 s, e; X } return 0;'):
  for e in ('return e;','return e - s;'):
      C('00ae5c24','P2Ob',z+OBJ+'u32 f(Ob* o) { %s }'%b.replace('X','fn_01058a48(o->fd, 0, 1, &s); fn_01058a48(o->fd, 0, 2, &e); fn_01058a48(o->fd, s, 0, &s); '+e))
P=stf('u64','fn_00ae1940',['const u8*','int'])
U='struct U { u32 x; }; '
B=['u64 f(void* t, U u, const u8* p) { u64 r = fn_00ae1940(p + OFF, 5); return r; }',
'static inline u64 g(const u8* p) { return fn_00ae1940(p + OFF, 5); } u64 f(void* t, U u, const u8* p) { return g(p); }',
'static inline u64 g(U u, const u8* p) { return fn_00ae1940(p + OFF, 5); } u64 f(void* t, U u, const u8* p) { return g(u, p); }',
'long f(void* t, U u, const u8* p) { return (long)fn_00ae1940(p + OFF, 5); }',
'struct K { u64 v; }; u64 f(void* t, U u, const u8* p) { K k; k.v = fn_00ae1940(p + OFF, 5); return k.v; }',
'u64 f(void* t, U u, const u8* p) { try { return fn_00ae1940(p + OFF, 5); } catch (...) { throw; } }',
'u64 f(void* t, U u, const u8* p) { volatile int q; return fn_00ae1940(p + OFF, 5); }',
'u64 f(void* t, U u, const u8* p) { u64 r = fn_00ae1940(p + OFF, 5); __asm__ volatile(""); return r; }',
'struct D { inline ~D() {} }; u64 f(void* t, U u, const u8* p) { D d; return fn_00ae1940(p + OFF, 5); }',
'struct T { virtual u64 v(U u, const u8* p); }; u64 T::v(U u, const u8* p) { return fn_00ae1940(p + OFF, 5); } u64 f(T* t, U u, const u8* p) { return t->T::v(u, p); }',
'u64 f(void* t, U u, const u8* p) { return fn_00ae1940(p + OFF, 5) & 0xffffffffffffffffull; }',
'double f(void* t, U u, const u8* p) { return 0; }',
]
P2=P.replace('__asm__("" : "=r"(r)','__asm__("" : "=r"(r)')
for a,o in (('00ae1a54',20),('00ae1a84',25)):
  for b in B[:-1]:
    for PP in (P,P.replace('static __attribute__((noinline)) ',''),'extern "C" u64 fn_00ae1940(const u8*, int);\n'):
      sg='Pv1UPKh' if 'T* t' not in b else 'P1T1UPKh'
      C(a,sg,z+PP+U+b.replace('OFF',str(o)))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print([(x[0],x[2][-7:-4]) for x in r][:20])
