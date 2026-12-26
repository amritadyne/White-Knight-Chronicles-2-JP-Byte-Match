import nx6; from nx6 import *
F.clear()
# 19a0
T9='struct T { u32 z[2]; u32 fmt; u16 ch; u16 y; u32 y2; u32 a20, a24, a28, a32; };\n'
for b in ('bool a = t->ch == 3 || t->ch == 1; bool b = t->a20 != 0 && t->a20 < t->a24 * t->a28; return t->fmt == 0x50534152 && a && b && t->a24 > 29 && t->a32 <= 255;',
 'bool a = t->ch == 3 || t->ch == 1; bool b = t->a20 != 0 && t->a20 < t->a24 * t->a28; if (t->fmt == 0x50534152 && a && b && t->a24 >= 30 && t->a32 <= 255) return 1; return 0;',
 'bool m = t->fmt == 0x50534152; bool a = t->ch == 3 || t->ch == 1; bool b = t->a20 != 0 && t->a20 < t->a24 * t->a28; bool c = t->a24 >= 30; bool d = t->a32 <= 255; return m && a && b && c && d;',
 'bool a = t->ch == 3 || t->ch == 1; bool b = t->a20 && t->a20 < t->a28 * t->a24; return t->fmt == 0x50534152 && a && b && t->a24 >= 30 && t->a32 < 256;',
 'u32 m = t->fmt; bool a = t->ch == 3 || t->ch == 1; bool b = t->a20 != 0 && t->a20 < t->a24 * t->a28; u32 c = t->a24, d = t->a32; return m == 0x50534152 && a && b && c >= 30 && d <= 255;'):
  for r_ in ('int','bool'): C('00ae19a0','P1T',z+T9+r_+' f(T* t) { %s }'%b)
# 071c
TB_='static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }\nstruct Tm { u32 z[2]; double d; };\n'
for g in ('extern Tm tm __asm__("lbl_TM");\n','Tm tm __asm__("lbl_TM");\n'):
 for ut in ('u64','u64 '):
  for b in ('s64 n = tb(); if (n >= t) return; s64 us = (u64)((double)(t - n) / tm.d); s64 ms = (us + 999) / 1000; if (ms == 0) ms = 1; slp(ms);','s64 n = tb(); if (n < t) { s64 us = (u64)((double)(t - n) / tm.d); s64 ms = (us + 999) / 1000; slp(ms ? ms : 1); }','s64 n = tb(); s64 d = t - n; if (n < t) { u64 us = (double)d / tm.d; s64 ms = ((s64)us + 999) / 1000; slp(ms ? ms : 1); }','s64 n = tb(); if (n >= t) return; s64 us = (u64)((double)(t - n) / tm.d); s64 ms = (us + 999) / 1000; slp(ms != 0 ? ms : 1);'):
   C('00ae071c','x',z+SC1.replace('slp(int n)','slp(u64 n)')+TB_+g+'void f(s64 t) { %s }'%b)
# 4374
for b in ('while (t->v3(&e)) { fn_00ae4078(t, e.n); if (e.b) { t->v4(); fn_00ae4374(t); t->v5(); } }','for (;;) { if (!t->v3(&e)) return; fn_00ae4078(t, e.n); if (e.b) { t->v4(); fn_00ae4374(t); t->v5(); } }'):
  for rc_ in ('f','fn'):
   V='struct T; struct En { bool b; u32 n; };\nstruct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool v3(En*); virtual void v4(); virtual void v5(); };\n'
   for a4 in ('u32','void*'):
    C('00ae4374','P1T',z+V+stf('void','fn_00ae4078',['T*',a4])+'void f(T* t) { En e; %s }'%b.replace('fn_00ae4374','f').replace('e.n)','(%s)e.n)'%a4))
# 2db8 307c
for a,g,r in (('00ae2db8','fn_00ae2b18','bool'),('00ae307c','fn_00ae2e00','int')):
  for h in ('u64','u32'):
   ps=['void*','u64','u64','u64','u32','u64','u32','u64','u64','u64','u32']
   C(a,'Pvyyyyyyyj',z+stf(r,g,ps).replace('__asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6), "r"(a7), "r"(a8), "r"(a9), "r"(a10));','__asm__ volatile("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6), "r"(a7), "r"(a8), "r"(a9), "r"(a10));')+'%s f(void* a, u64 b, u64 c, u64 d, u64 e, u64 g, u64 h, u64 i, u32 j) { return %s(a, b, c, d, 0, e, 0, g, h, i, j); }'%(r,g))
# 1ab4
P19=stf('int','fn_00ae1970',['const void*'])
for b in ('return t->w16 == 0 || fn_00ae1970(p) == -1;','int r = fn_00ae1970(p); return t->w16 == 0 || r == -1;','bool a = t->w16 == 0; int r = fn_00ae1970(p); return a || r == -1;','bool a = t->w16 == 0; bool r = fn_00ae1970(p) == -1; return a || r;','bool a = t->w16 == 0; int r = fn_00ae1970(p); if (a) return 1; return r == -1;'):
  for ty in ('int','s64'):
    C('00ae1ab4','P1T1UPKv',z+P19.replace('int fn','%s fn'%ty).replace('int r','%s r'%ty)+'struct T { u32 z[4]; int w16; }; struct U { u8 x[4]; };\nint f(T* t, U u, const void* p) { %s }'%b.replace('int r','%s r'%ty))
# 04ec
LG='extern "C" { void fn_00adea8c(const char*, ...); char* fn_00bcdd90(int); void fn_00ab6d6c(void*); }\n#define likely(x) __builtin_expect(!!(x), 1)\n'
SCL=sc(1)
for b in ('if (!likely(t->id)) fn_00adea8c("deleting invalid rwlock \'%s\'\\n", t->nm); else { int r = sc1(t->id, 121); if (!likely(r == 0)) fn_00adea8c(M, t->nm, r, fn_00bcdd90(r)); } fn_00ab6d6c(t);','if (likely(t->id)) { int r = sc1(t->id, 121); if (!likely(r == 0)) fn_00adea8c(M, t->nm, r, fn_00bcdd90(r)); } else fn_00adea8c("deleting invalid rwlock \'%s\'\\n", t->nm); fn_00ab6d6c(t);','if (likely(t->id != 0)) { int r = sc1(t->id, 121); if (__builtin_expect(r != 0, 0)) { const char* n = t->nm; fn_00adea8c(M, n, r, fn_00bcdd90(r)); } } else fn_00adea8c("deleting invalid rwlock \'%s\'\\n", t->nm); fn_00ab6d6c(t);'):
    C('00ae04ec','P1T',z+SCL+LG+'extern const char M[];\nstruct T { u32 z[2]; const char* nm; u32 id; };\nvoid f(T* t) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],16); print([(x[0],x[2][-7:-4]) for x in r][:5])
