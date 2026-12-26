import oa2; from oa2 import *
q0=[x[1] for x in F['00ada5e0']]; F.clear()
_v=[q for x in G['00adf134'][12:13] for q in var(x,0)]; s=_v[2]; s=s[:s.index('// as')] if '// as' in s else s
e=s.rindex('fn_00bcdd90(r)); ')
for t_ in ('t->c.a = xa; t->c.b = xb; ','t->c.b = xb; t->c.a = xa; ','t->c = x; ','t->c.a = x.a; t->c.b = x.b; ','t->c.b = x.b; t->c.a = x.a; ','Cd* c2 = &t->c; c2->b = xb; c2->a = xa; ','Cd* c2 = &t->c; c2->b = x.b; c2->a = x.a; '):
  tail=s[e:]; k=tail.index(') {') if ') {' in tail else 0
  tt=re.sub(r"fn_00bcdd90\(r\)\); .*?\}",'fn_00bcdd90(r)); '+t_+'}',tail,1,re.S)
  F.setdefault('00adf134',[]).append(('',s[:e]+tt))
# 57c pool free
for d in ('s32 i = ((int)p - (int)&pl.e[0]) / 304;','u32 i = p - pl.e;','s32 i = p - pl.e;'):
  for g in ('i / 64','i >> 6'):
   for w in range(4):
    for ty in ('u64','s64'):
     b=['if (i <= 255) { int k = %s; %s m = (%s)1 << (63 - (i - k * 64)); if (pl.b[k] & m) pl.b[k] &= ~m; }','if (i > 255) return; int k = %s; %s m = (%s)1 << (63 - (i - k * 64)); if ((pl.b[k] & m) == 0) return; pl.b[k] = pl.b[k] & ~m;','if ((u32)i > 255) return; int k = %s; %s m = (%s)1 << (63 - i %% 64); if (pl.b[k] & m) pl.b[k] &= ~m; ','int k = %s; int j = i %% 64; %s m; if (likely((u32)i <= 255)) { m = (%s)1 << (63 - j); if (likely((pl.b[k] & m) != 0)) pl.b[k] &= ~m; }'][w]%(g,ty,ty)
     C('00ada57c','P1E',z+'struct E { u32 a[76]; }; struct PL { %s b[4]; E e[256]; }; extern PL pl __asm__("lbl_PL");\nvoid f(E* p) { %s %s }'%(ty,d,b))
# 5300 0b20 03a4
VX='extern "C" { bool fn_00c5f334(void*); }\n'
for lg in ('extern "C" { static __attribute__((noinline)) void fn_00ad4fac(void* a, const char* b, u8 c) { __asm__ volatile("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }\n',):
  for ty in ('u8','u32','int'):
   for arg in ('(u8)x','x'):
    for st_ in ('"x"','lbl_ST'):
     C('00ad5300','Pv'+{'u8':'h','u32':'j','int':'i'}[ty],z+VX+lg+'extern const char lbl_ST[];\nvoid f(void* p, %s x) { if (likely(fn_00c5f334(p))) fn_00ad4fac(p, %s, %s); }'%(ty,st_,arg))
AT='static inline int inc(int* p) { int n; __asm__ volatile("isync"); return n; }\n'
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],50); print([(x[0],x[2][-7:-4]) for x in r][:4])
