import nx5; from nx5 import *
F.clear()
lp='while (*(volatile u32*)&l->g != 4096) slp(30);'
for v in ('','volatile '):
    C('00ae3360','Pv',z+SC1+'struct Lb { %su32 p, g, r; }; extern "C" { void fn_00ae3564(void*, u32); Lb* fn_01058d68(); void* fn_01058d08(); void* fn_01058d28(); void fn_01058d48(void*, void*); }\nvoid f(void* c) { fn_00ae3564(c, 4096); __asm__ volatile("sync"); Lb* l = fn_01058d68(); l->p = 4096; %s void* a = fn_01058d08(); void* b = fn_01058d28(); fn_01058d48(a, b); }'%(v,lp))
    for ty in ('u32','void*'):
      C('00ae3450','Pvj',z+SC1+stf('void','fn_00ae33f8',['void*'])+'struct Lb { %su32 p, g, r; }; extern "C" { void fn_00ae34d0(void*, %s); Lb* fn_01058d68(); }\nvoid f(void* c, u32 v) { fn_00ae34d0(c, %s); fn_00ae33f8(c); Lb* l = fn_01058d68(); %s }'%(v,ty,'v' if ty=='u32' else '(void*)v',lp.replace('4096','v').replace('l->g','l->r')))
XP='#define likely(x) __builtin_expect(!!(x), 1)\n'
for b in ('if (likely(fn_00c5f30c(t)) && likely(fn_00c5f334(t->p))) { X } return -1;','if (likely(fn_00c5f30c(t))) if (likely(fn_00c5f334(t->p))) { X } return -1;','s64 r = -1; if (likely(fn_00c5f30c(t)) && likely(fn_00c5f334(t->p))) { Y } return r;','if (!likely(fn_00c5f30c(t))) return -1; if (!likely(fn_00c5f334(t->p))) return -1; X'):
  for x,y in (('Lk l(t->p->m); return t->v;','Lk l(t->p->m); r = t->v;'),('Mx* m = &t->p->m; m->lk(); s64 q = t->v; m->ul(); return q;','Mx* m = &t->p->m; m->lk(); r = t->v; m->ul();')):
    C('00ae28a4','P1T',z+XP+L+'s64 f(T* t) { %s }'%b.replace('X',x).replace('Y',y))
TT='struct T { u32 vt; u8* p; u32 n; u32 rd(void* d, u32 o, u32 k); inline u32 cl(u32 o, u32 k) { if (n <= o) return 0; if (o + k > n) return n - o; return k; } };\n'
for b in ('if (n <= o) return 0; u32 r = k; if (o + k > n) r = n - o; fn_00ae5244(d, p + o, r); return r;','const u8* s = p + o; if (n <= o) return 0; if (o + k > n) k = n - o; fn_00ae5244(d, s, k); return k;','u32 e = o + k; const u8* s = p + o; u32 r = 0; if (n > o) { r = e > n ? n - o : k; fn_00ae5244(d, s, r); } return r;','u32 r = 0; if (n > o) { if (o + k > n) k = n - o; r = k; fn_00ae5244(d, p + o, r); } return r;','u64 r = 0; if (n > o) { r = o + k > n ? n - o : k; fn_00ae5244(d, p + o, r); } return r;','u32 r = 0; if (n > o) { if (o + k <= n) r = k; else r = n - o; fn_00ae5244(d, p + o, r); } return r;','if (n > o) { u64 r; if (o + k > n) r = n - o; else r = k; fn_00ae5244(d, p + o, r); return r; } return 0;','if (n <= o) return 0; if (o + k > n) k = n - o; u64 r = k; fn_00ae5244(d, p + o, r); return r;'):
  for i_ in ('(u32)(p + o)','&p[o]'):
    for tc in ('void*','u32'):
      s5=stf('void','fn_00ae5244',[tc,'const void*','u64'])
      s=z+s5+TT+'u32 T::rd(void* d, u32 o, u32 k) { %s }'%b
      if tc=='u32': s=s.replace('fn_00ae5244(d,','fn_00ae5244((u32)d,')
      if i_!='&p[o]': s=s.replace('p + o','p + o')
      else: s=s.replace('fn_00ae5244(d, p + o','fn_00ae5244(d, &p[o]').replace('p + o; ','o + p; ')
      F.setdefault('00ae4488',[]).append(('',__import__('mab').W0+s+'\n// as ._ZN1T2rdEPvjj 00ae4488\n'))
HDS=['struct Hd { u16 i, g; Hd(u16 a, u16 b) : i(a), g(b) {} };\n','struct Hd { u16 i, g; };\nstatic inline Hd mk(u16 a, u16 b) { Hd h; h.i = a; h.g = b; return h; }\n','struct Hd { u16 i, g; Hd(int a, int b) { i = a; g = b; } };\n']
for k,hd in enumerate(HDS):
  for rt in ('int','u16'):
    G53='extern "C" { static __attribute__((noinline)) %s fn_00ae53b0() { %s r; __asm__("" : "=r"(r)); stub_any(); return r; } }\n'%(rt,rt)
    for b in ('for (int i = 0; i < 8; i++) if (!t->o[i]) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; return Hd(i, g); } return Hd(0, 0);','for (int i = 0; i < 8; i++) { if (t->o[i] == 0) { t->o[i] = o; t->g[i] = fn_00ae53b0(); return Hd(i, t->g[i]); } } return Hd(0, 0);','for (int i = 0; i < 8; i++) if (!t->o[i]) { t->o[i] = o; int g = fn_00ae53b0(); t->g[i] = g; return Hd(i, g); } return Hd(0, 0);'):
      if k==1: b=b.replace('return Hd(','return mk(')
      C('00ae54ac','P2TbP2Ob',z+VO+hd+TB+G53+'Hd f(Tb* t, Ob* o) { %s }'%b)
      C('00ae54ac','P2TbP2Ob',z+VO+hd+TB+G53+'Hd f(Tb* t, Ob* o) { %s }'%b.replace('return ','Hd r = ',0).replace('return Hd(i, g);','Hd h(i, g); return h;'))
SY2=SY
for hd in ('struct Hd { u16 i, g; };\n','struct Hd { u16 i, g; Hd() {} Hd(int a, int b) { i = a; g = b; } };\n'):
 for b in ('return fn_00ae54ac(fn_00ae582c(), fn_00ae582c()->v2(a));','Sy* s = fn_00ae582c(); return fn_00ae54ac(s, fn_00ae582c()->v2(a));','return fn_00ae582c()->fn_00ae54ac(fn_00ae582c()->v2(a));'):
  for q in ('Ob*','void*'):
    C('00ae58d0','i',z+'struct Ob; '+hd+ob(2,q+' v2(int)','Sy')+SY+'extern "C" { static __attribute__((noinline)) Hd fn_00ae54ac(Sy* s, %s o) { stub_any(); __asm__ volatile("" : : "r"(s), "r"(o)); return Hd(); } }\nHd f(int a) { %s }'%(q,b.replace('fn_00ae582c()->fn_00ae54ac(','fn_00ae54ac(fn_00ae582c(), ')))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],16); print([(x[0],x[2][-7:-4]) for x in r][:5])
