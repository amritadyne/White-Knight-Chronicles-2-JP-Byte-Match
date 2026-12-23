from h69 import *
W='#include "wkc2.h"\n'
T={}
for (i,b),rt,at in itertools.product(enumerate(['u8 r = n > 1 ? stub_009a0b98(g.c, fn_00bca9a0(a->s)) : 2;','u8 r = 2; if (n > 1) r = stub_009a0b98(g.c, fn_00bca9a0(a->s));','u8 r; if (n > 1) r = stub_009a0b98(g.c, fn_00bca9a0(a->s)); else r = 2;','int r = 2; if (n > 1) r = stub_009a0b98(g.c, fn_00bca9a0(a->s));','int r = n > 1 ? stub_009a0b98(g.c, fn_00bca9a0(a->s)) : 2;']),('int','u8','void*'),('u8','int','u32')):
 for nm in (0,1):
  for ord_ in (0,1):
   nn='const char* t = fn_00bc9020(a); ' 
   body=nn+b+' ' if ord_==0 else b+' '+nn
   T[f'{i}{rt[0]}{at[0]}{nm}{ord_}']=W+'struct C; struct A { char p[8]; char s[4]; }; struct G { char p[4]; u8 st; char q[7]; C* c; }; extern G g;\nextern "C" { const char* fn_00bc9020(A*); const char* fn_00bca9a0(char*); static __attribute__((noinline)) '+rt+' stub_009a0b98(C* c, const char* s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(c), "r"(s)); return ('+rt+')r; }\nstatic __attribute__((noinline)) int stub_0099d530(C* c, int k, const char* s, '+at+' r) { int q; __asm__ volatile ("" : "=r"(q) : "r"(c), "r"(k), "r"(s), "r"(r)); return q; }\nint fn_009a1038(A* a, int n) { '+body+'stub_0099d530(g.c, 3, t, '+('(u8)r' if nm else 'r')+'); g.st = 6; return 1; } }\n'
sv(0x9a1038,T,3)
T={}
for (i,l),(j,(f,s1,s0)),n in itertools.product(enumerate(['for (u32 i = 0; i < a->n; i++) { X }','for (int i = 0; i < a->n; i++) { X }','for (u32 i = 0; i < a->n; ++i) { R& r = a->list[i]; Y }','R* r_ = a->list; for (u32 i = 0; i < a->n; i++, r_++) { R& r = *r_; Y }','u32 n = a->n; for (u32 i = 0; i < n; i++) { X }']),enumerate([('u32 f;','F |= 2;','F &= ~2;'),('u32 f;','F |= 2;','F &= 0xfffffffd;'),('u32 a:30, b:1, c:1;','B = 1;','B = 0;'),('u32 a:30; bool b:1; u32 c:1;','B = b;','B = b;'),('u32 a:30, b:1, c:1;','B = b;','B = b;'),('s32 a:30, b:1, c:1;','B = b;','B = b;'),('u32 f;','F |= 2;','F &= ~2ull;'),('int f;','F |= 2;','F &= ~2;')]),('bool','u8')):
  R='r' if 'Y' in l else 'a->list[i]'
  s1=s1.replace('F',R+'.f').replace('B',R+'.b'); s0=s0.replace('F',R+'.f').replace('B',R+'.b')
  for k,z in enumerate(['if (b) S1 else S0','if (b) { S1 } else { S0 }','if (!b) S0 else S1']):
   T[f'{i}{j}{k}{n[0]}']=W+'struct R { char p[136]; '+f+' }; struct A { char p[8]; R* list; u32 n; };\nextern "C" void fn_00197bb0(A* a, '+n+' b) { '+re.sub('[XY]',lambda m:z.replace('S1',s1).replace('S0',s0),l)+' }\n'
sv(0x197bb0,T,4)
