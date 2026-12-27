from alt import *
P1='extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
V=[]
g='static inline u64 g48(const u16* a, const u16* b, const u16* c) { return ((u64)*c << 32) | (*b << 16) | *a; }\nstatic inline void s48(u16* a, u16* b, u16* c, u64 v) { *a = v; *b = v >> 16; *c = v >> 32; }\n'
for h2 in ('static int __attribute__((noinline)) stub_00a91634() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\n','static void __attribute__((noinline)) stub_00a91634() { __asm__ volatile ("" : : : "memory"); }\n'):
 for g2 in (g,g.replace('((u64)*c << 32) | (*b << 16) | *a','((u64)*c << 32) | *a | (*b << 16)')):
  for sg in ('void','int'):
   for k in (0,1,2,3):
    A=['s48(p, p + 1, p + 2, g48(p, p + 1, p + 2) | ((s64)1 << n));','u16* q = p + 1; u16* r = p + 2; u64 v = ((u64)*r << 32 | *p) | (*q << 16 | (u64)1 << n); *p = v; *q = v >> 16; *r = v >> 32;','u16* q = p + 1; u16* r = p + 2; s64 v = ((s64)*r << 32 | *p) | (*q << 16 | (s64)1 << n); *p = v; *q = v >> 16; *r = v >> 32;','u16* q = &p[1]; u16* r = &p[2]; u64 lo = *p, mi = *q << 16, hi = *r; u64 v = (hi << 32) | lo | (mi | ((u64)1 << n)); *p = v; *q = v >> 16; *r = v >> 32;'][k]
    V.append('#include "wkc2.h"\n'+P1+h2+g2+'%s f(u16* p, int n) { if ((u32)(n - 6) <= 31) { stub_00a92520(); %s stub_00a91634(); } }\n// as ._Z1fPti 00aa6dcc\n'%(sg,A))
V=[v.replace('stub_','fn_') for v in V if 'asm' not in v.split('g48')[0]] or [re.sub(r'static[^\n]*asm[^\n]*\n','',v).replace('stub_','fn_') for v in V]
run('00aa6dcc',V,900)
