import os
S_=os.environ['S']; z=open(S_+'/u2/yw1.py').read().split("O=[(h,b)]")[0]; exec(z)
LG2=LG.replace(' void fn_00aa5d44(void*, const char*, int, const char*, ...); void fn_00aa5b28(const char*, ...);','')+''.join('static void __attribute__((noinline)) %s { __asm__ volatile ("" : : : "memory"); }\n'%x for x in ('stub_00aa5d44(void*, const char*, int, const char*, ...)','stub_00aa5b28(const char*, ...)'))
O=[(h.replace(LG,LG2),b.replace('fn_00aa5d44','stub_00aa5d44').replace('fn_00aa5b28','stub_00aa5b28'))]
A('00aa65d0','','v',O,'void',1100)
O=[]
h2=LG+'struct Rg { int a, b, c, d; }; struct Gc { int z[3]; int m_12, m_16; int y[30]; %s }; extern "C" { extern Gc g_01539b38_; }\n'
e='if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxvo.c", 178, "invalid category range (%d,%d,%d,%d)\\n", k, x, a, b);'
for st in ('Rg m_140[32];',):
 for c1 in ('s < lo || hi < s','lo > s || hi < s','s < lo || s > hi'):
  c2=c1.replace('s ','t ').replace(' s',' t')
  for pre in ('int lo = g_01539b38_.m_12, hi = g_01539b38_.m_16; int s = a + lo, t = b + lo;',):
   for w in ('Rg* r = &g_01539b38_.m_140[k]; r->d = s; r->c = t - s + 1; r->a = s; r->b = t;','Rg* r = &g_01539b38_.m_140[k]; r->a = s; r->b = t; r->c = t - s + 1; r->d = s;'):
    O.append((h2%st,'if ((u32)k <= 31 && x == 0 && a <= b) { %s if (!(%s) && !(%s)) { %s return; } } %s'%(pre,c1,c2,w,e)))
    O.append((h2%st,'int lo, hi, s, t; if ((u32)k > 31 || x != 0 || a > b || (lo = g_01539b38_.m_12, s = a + lo, hi = g_01539b38_.m_16, %s) || (t = b + lo, %s)) { %s return; } %s'%(c1,c2,e,w)))
A('00aa7eac','int k, int x, int a, int b','iiii',O,'void',900)
O=[]
h3='struct Tb { int a, b; }; struct Ts { int on; Tb* p; int n; }; extern "C" { extern Tb g_013548dc_[]; extern Ts g_0153abc4_; int fn_00aa8158(const void*, const void*); Tb* fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); }\n'
for st in (stub('void','stub_00aa8188',''),'extern "C" void fn_00aa8188();\n'):
 er=('stub' if 'static' in st else 'fn')+'_00aa8188(); return 0;'
 for cp in ('for (Tb* s = g_013548dc_; s->a; s++) *d++ = *s;','for (int i = 0; g_013548dc_[i].a; i++) d[i] = g_013548dc_[i];','Tb* s = g_013548dc_; while (s->a) { *d = *s; d++; s++; }'):
  for cn in ('for (Tb* s = g_013548dc_; s->a; s++) g_0153abc4_.n++;','int n = 0; while (g_013548dc_[n].a) n++; g_0153abc4_.n = n;','for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.n++;'):
   O.append((h3+st,'g_0153abc4_.on = 1; g_0153abc4_.p = 0; g_0153abc4_.n = 0; %s Tb* d = fn_00aa6780(g_0153abc4_.n * 8, 1); g_0153abc4_.p = d; if (!d) { %s } %s fn_00bc9690(g_0153abc4_.p, g_0153abc4_.n, 8, fn_00aa8158); return 1;'%(cn,er,cp)))
A('00aa81d8','','v',O,'int',900)
