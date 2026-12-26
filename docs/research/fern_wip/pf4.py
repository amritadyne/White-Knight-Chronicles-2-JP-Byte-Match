import pf1
from pf1 import *
O=dict(F); F.clear()
a='00ae5244'; F[a]=[]
def lb(k,t,o):
    A='%s* a = (%s*)d;'%(t,t); B='const %s* b = (const %s*)s;'%(t,t)
    C='u64 c = n >> %d;'%k
    return '{ '+{0:B+A+C,1:B+C+A,2:C+B+A,3:A+B+C}[o]+' for (; c != 0; c--) *a++ = *b++; }'
def lh(k,t,o): return 'cp%d%s((%s*)d, (const %s*)s, n >> %d);'%(o,t,t,t,k) if o<2 else 'cp%d%s((const %s*)s, (%s*)d, n >> %d);'%(o,t,t,t,k)
def hp(t): return ''.join('static inline void cp%d%s(%s, u64 c) { %s }\n'%(o,t,('%s* a, const %s* b'%(t,t)) if o<2 else 'const %s* b, %s* a'%(t,t),['for (; c != 0; c--) *a++ = *b++;','while (c != 0) { *a = *b; b++; a++; c--; }','for (; c != 0; c--) *a++ = *b++;'][o]) for o in range(3))
def big(f,o,n='d, s, n'): return 'u64 x = (u32)d, y = (u32)s; if ((x & 15) == 0 && (y & 15) == 0 && (n & 15) == 0) '+f(4,'vu8',o)+' else if ((x & 7) == 0 && (y & 7) == 0 && (n & 7) == 0) '+f(3,'u64',o)+' else if ((x & 3) == 0 && (y & 3) == 0 && (n & 3) == 0) '+f(2,'u32',o)+' else fn_00bc8580(d, s, n);'
h='typedef __attribute__((altivec(vector__))) unsigned char vu8;\n'+hd
by='u8* a = (u8*)d; const u8* b = (const u8*)s; for (; n != 0; n--) *a++ = *b++;'
for o in range(4): F[a].append(h+'void f(void* d, const void* s, u64 n) { if (n < 16) { %s } else { %s } }'%(by,big(lb,o)))
for o in range(3): F[a].append(h+hp('vu8')+hp('u64')+hp('u32')+'void f(void* d, const void* s, u64 n) { if (n < 16) { %s } else { %s } }'%(by,big(lh,o)))
for o in range(3):
  for q in ('const char* b = (const char*)s; char* a = (char*)d;','char* a = (char*)d; const char* b = (const char*)s;'):
    F[a].append(h+hp('vu8')+hp('u64')+hp('u32')+hp('u8')+'void f(void* d, const void* s, u64 n) { if (n < 16) { %s } else { %s } }'%(lh(0,'u8',o),big(lh,o)))
a='00ae1f48'; F[a]=[]
H=P+'struct K { u8 b[16]; }; struct T { u32 z[6]; u32 es; u32 n; u32 z1[6]; u8 z2; bool srt; };\nextern "C" { void* fn_00bcdd60(const void*, const void*, u32, u32, int (*)(const void*, const void*)); int fn_00bcdc70(const void*, const void*, u32); }\nextern "C" int fn_00ae2110(const void*, const void*);\n'
BS='K x = *k; '
for lp in ('u32 n = t->n; char* q = p; for (u32 i = 0; i != n; i++) { char* c = q; if (fn_00bcdc70(c, k, 16) == 0) return c; q = c + t->es; } return 0;','for (u32 i = 0, n = t->n; i != n; i++) { if (fn_00bcdc70(p, k, 16) == 0) return p; p += t->es; } return 0;','int n = t->n; for (int i = 0; i != n; i++) { if (fn_00bcdc70(p, k, 16) == 0) return p; p = p + t->es; } return 0;'):
  L='static inline char* ls(T* t, char* p, const K* k) { '+lp+' }\n'
  B='static inline char* bs(T* t, char* p, @K) { @x return (char*)fn_00bcdd60(&x, p, t->n, t->es, fn_00ae2110); }\n'
  for b in (B.replace('@K','const K* k').replace('@x','K x = *k;'),B.replace('@K','K x').replace('@x','')):
    ar='*k' if 'K x)' in b else 'k'
    F[a]+=[H+L+b+'char* f(T* t, char* p, const K* k) { if (unlikely(p == 0)) return 0; if (t->srt) return bs(t, p, '+ar+'); return ls(t, p, k); }',
     H+L+b+'char* f(T* t, char* p, const K* k) { char* r = 0; if (likely(p != 0)) { if (t->srt) r = bs(t, p, '+ar+'); else r = ls(t, p, k); } return r; }',
     H+L+b+'char* f(T* t, char* p, const K* k) { if (unlikely(p == 0)) return 0; return t->srt ? bs(t, p, '+ar+') : ls(t, p, k); }',
     H+L.replace('{ u32 n','{ if (unlikely(p == 0)) return 0; u32 n')+b+'static inline char* g(T* t, char* p, const K* k) { if (unlikely(p == 0)) return 0; if (t->srt) return bs(t, p, '+ar+'); return ls(t, p, k); }\nchar* f(T* t, char* p, const K* k) { return g(t, p, k); }']
if __name__=='__main__': run(1000)
