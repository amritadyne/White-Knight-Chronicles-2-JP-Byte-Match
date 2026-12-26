import pf1
from pf1 import *
O=dict(F); F.clear()
a='00ae5244'; F[a]=[]
def l3(k,t): return '{ u64 c = n >> %d; %s* a = (%s*)d; const %s* b = (const %s*)s; for (; c != 0; c--) *a++ = *b++; }'%(k,t,t,t,t)
big='u64 x = (u32)d, y = (u32)s; if ((x & 15) == 0 && (y & 15) == 0 && (n & 15) == 0) '+l3(4,'vu8')+' else if ((x & 7) == 0 && (y & 7) == 0 && (n & 7) == 0) '+l3(3,'u64')+' else if ((x & 3) == 0 && (y & 3) == 0 && (n & 3) == 0) '+l3(2,'u32')+' else fn_00bc8580(d, s, n);'
for c in ('n < 16','n <= 15'):
  for by in ('u8* a = (u8*)d; const u8* b = (const u8*)s; for (; n != 0; n--) *a++ = *b++;','u8* a = (u8*)d; const u8* b = (const u8*)s; while (n--) *a++ = *b++;','for (u64 i = 0; i < n; i++) ((u8*)d)[i] = ((const u8*)s)[i];'):
    for v in ('vu8','vu32'):
      F[a].append(('typedef __attribute__((altivec(vector__))) unsigned char vu8;\ntypedef __attribute__((altivec(vector__))) unsigned int vu32;\n'+hd+'void f(void* d, const void* s, u64 n) { if (%s) { %s } else { %s } }'%(c,by,big)).replace('(vu8*)','(%s*)'%v).replace('vu8* a','%s* a'%v).replace('const vu8*','const %s*'%v))
a='00ae1f48'; F[a]=[]
for K,cp in (('struct K { u8 b[16]; };','K x = *k;'),('struct K { u8 b[16]; }; struct KP { K k; u32 z[4]; };','KP xx; K& x = xx.k; x = *k;'),('struct K { u8 b[16]; }; struct KP { K k; u32 z[2]; };','KP xx; K& x = xx.k; x = *k;')):
 for ret in ('char* r;','char* r = 0;'):
  for lp in ('u32 n = t->n; for (u32 i = 0; i != n; i++, p += t->es) { r = p; if (fn_00bcdc70(p, k, 16) == 0) return r; } r = 0;','int n = t->n; r = p; for (int i = 0; i < n; i++) { if (fn_00bcdc70(r, k, 16) == 0) return r; r += t->es; } r = 0;','u32 n = t->n; r = p; for (u32 i = 0; i != n; i++) { if (fn_00bcdc70(r, k, 16) == 0) return r; r = r + t->es; } r = 0;'):
   for g in ('if (unlikely(p == 0)) return 0;','if (unlikely(p == 0)) { r = 0; return r; }','if (likely(p != 0)) {'):
    F[a].append(P+K+' struct T { u32 z[6]; u32 es; u32 n; u32 z1[6]; u8 z2; bool srt; };\nextern "C" { void* fn_00bcdd60(const void*, const void*, u32, u32, int (*)(const void*, const void*)); int fn_00bcdc70(const void*, const void*, u32); }\nextern "C" int fn_00ae2110(const void*, const void*);\nchar* f(T* t, char* p, const K* k) { '+ret+' '+g+' if (t->srt) { '+cp+' r = (char*)fn_00bcdd60(&x, p, t->n, t->es, fn_00ae2110); } else { '+lp+' } '+('} else r = 0; ' if g.endswith('{') else '')+'return r; }')
a='00ae30c0'; F[a]=[]
for x in O[a]:
    if 'void* f(' in x: x2=x
    y=x.replace('return buf; }','return (R)buf; }')
    b=x[x.index('fn_00bc80a0((void*)buf'):]
    for r in ('u32 q = (u32)buf;','Q* q = (Q*)buf;'):
        z=b.replace('(void*)buf','(void*)q').replace('(u32)buf + 128','(u32)q + 128').replace('return buf;','return @R q;')
        w=x[:x.index('fn_00bc80a0((void*)buf')]+r+' '+z
        T='void*' if 'void* f(' in x else 'u32'
        w=w.replace('@R','('+T+')')
        if 'Q*' in r: w=w.replace('#define AS','struct Q { u32 z; };\n#define AS')
        F[a]+=[w,w.replace('(u32)q + 128','(u32)buf + 128'),w.replace('(((u32)buf & 127)','(((u32)q & 127)').replace(r+' ','').replace('AS((((u32)q',r+' AS((((u32)q')]
if __name__=='__main__': run(1000)
