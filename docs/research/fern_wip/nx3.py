import nx2; from nx2 import *
F.clear()
P3='extern "C" u64 fn_00ae1940(const u8*, int);\n'
WK='extern "C" u64 __attribute__((weak, noinline)) fn_00ae1940(const u8* p, int n) { u64 r = 0; for (int i = 0; i < n; i++) r = (r << 8) | *p++; return r; }\n'
for a,o in (('00ae1a54',20),('00ae1a84',25)):
  for PP in (P3,WK,P):
    for U in ('struct U { u8 x[4]; }; ','struct U { u16 a, b; }; ','struct U { u32 x; }; ','struct U { u8 x[3]; }; ','struct U { u32 x; U(); U(const U&); }; '):
      for b in ('u64 f(void* t, U u, const u8* p) { return fn_00ae1940(p + OFF, 5); }','static inline u64 g(U u, const u8* p) { return fn_00ae1940(p + OFF, 5); } u64 f(void* t, U u, const u8* p) { return g(u, p); }'):
        C(a,'Pv1UPKh',z+PP+U+b.replace('OFF',str(o)))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print([(x[0],x[2][-7:-4]) for x in r][:20])
