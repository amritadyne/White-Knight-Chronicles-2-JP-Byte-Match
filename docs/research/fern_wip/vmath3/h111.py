from h69 import *
W='#include "wkc2.h"\n'
T={}
for vt,rt,at,cast,form in itertools.product(('u8','int','u32','s8','bool','u64','E','void*'),('int','u8','E','u32','s8','u64'),('u8','int','u32','u64','E'),('','(u8)','(u64)(u8)','(u32)(u8)'),(0,1)):
   if vt=='void*' or (vt=='E') != (rt=='E'): continue
   b=('T_ r = n > 1 ? stub_009a0b98(g.c, fn_00bca9a0(a->s)) : (T_)2;' if form==0 else 'T_ r = (T_)2; if (n > 1) r = (T_)stub_009a0b98(g.c, fn_00bca9a0(a->s));').replace('T_',vt)
   if form==0 and rt!=vt: b=b.replace('? stub','? (%s)stub'%vt)
   if at=='E' and vt!='E': continue
   c=cast if at!='E' else ''
   T[f'{vt}.{rt}.{at}.{cast}.{form}']=W+'enum E { E0, E1, E2, E9 = 255 }; struct C; struct A { char p[8]; char s[4]; }; struct G { char p[4]; u8 st; char q[7]; C* c; }; extern G g;\nextern "C" { const char* fn_00bc9020(A*); const char* fn_00bca9a0(char*); static __attribute__((noinline)) '+rt+' stub_009a0b98(C* c, const char* s) { '+rt+' r; __asm__ volatile ("" : "=r"(r) : "r"(c), "r"(s)); return r; }\nstatic __attribute__((noinline)) int stub_0099d530(C* c, int k, const char* s, '+at+' r) { int q; __asm__ volatile ("" : "=r"(q) : "r"(c), "r"(k), "r"(s), "r"(r)); return q; }\nint fn_009a1038(A* a, int n) { const char* t = fn_00bc9020(a); '+b+' stub_0099d530(g.c, 3, t, '+c+'r); g.st = 6; return 1; } }\n'
sv(0x9a1038,T,4)
T={}
for (i,l),(j,fl),(k,z),n,o in itertools.product(enumerate(['R* r = a->list; u32 n = a->n; for (u32 i = 0; i < n; i++, r++) { X }','R* r = a->list; for (u32 i = 0; i < a->n; i++, r++) { X }','R* r = a->list; u32 n = a->n; for (u32 i = 0; i < n; i++) { Y }','R* r = a->list; u32 n = a->n; for (; n; n--, r++) { X }','R* r = a->list; u32 n = a->n; while (n--) { X r++; }','R* r = a->list; R* e = r + a->n; for (; r != e; r++) { X }','Q* q = &a->list->m; u32 n = a->n; for (u32 i = 0; i < n; i++) { q->set(b); q = (Q*)((char*)q + 140); }','char* q = (char*)a->list + 136; u32 n = a->n; for (u32 i = 0; i < n; i++) { ((Q*)q)->set(b); q += 140; }']),enumerate(['if (b) f |= 2; else f &= ~2;','if (b) { f |= 2; } else { f &= ~2ull; }','if (b) f = f | 2; else f = f & 0xfffffffdull;']),enumerate(['r->m.set(b);','Q& q = r->m; q.set(b);','r->set(b);']),('bool','u8'),(0,1)):
  l=l.replace('X',z).replace('Y',z.replace('r->','r[i].'))
  T[f'{i}{j}{k}{n[0]}{o}']=W+'struct Q { u32 f; inline void set('+n+' b) { '+fl+' } }; struct R { char p[136]; Q m; inline void set('+n+' b) { m.set(b); } }; struct A { char p[8]; R* list; u32 n; };\nextern "C" void fn_00197bb0(A* a, '+n+' b) { '+('if (!a->n) return; ' if o else '')+l+' }\n'
sv(0x197bb0,T,4)
