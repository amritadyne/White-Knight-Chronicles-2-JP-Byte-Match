import bat,re,os,itertools,pad
from stl import stf
H='''#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_SG");
struct U { u16 a, b; }; struct X;
struct At { Al* al; u32 b, c; u64 d, e; CT };
struct Q { virtual void v0(); };
extern "C" { bool fn_00ac7650(); void fn_00adea8c(const char*, ...); bool fn_00c5eb48(X*); Q* fn_00ac8b04(X*); void fn_00ac96f4(X*); }
'''
L=[]
S1=stf('Q*','fn_00ad0184',['X*','const At*'])
for ct in ('','At() : al(0), b(0), c(0), d(0), e(0) {}','At(Al* x, u32 y, u32 w) : al(x), b(y), c(w), d(0), e(0) {}'):
  for sig in ('X* x, Al* al, U u, u32 b, u32 c, U v',):
    for body in (['At a; a.al = al; a.b = b; a.c = c; a.d = 0; a.e = 0; return fn_00ad0184(x, &a);','At a = { al, b, c, 0, 0 }; return fn_00ad0184(x, &a);','At a; a.d = 0; a.e = 0; a.al = al; a.b = b; a.c = c; return fn_00ad0184(x, &a);','At a; a.e = 0; a.d = 0; a.al = al; a.b = b; a.c = c; return fn_00ad0184(x, &a);'] if not ct.startswith('At(A') else ['At a(al, b, c); return fn_00ad0184(x, &a);']):
      if ct and '= {' in body: continue
      L.append(H.replace('CT',ct)+S1+'Q* f(%s) { %s }\n// as ._Z1fP1XP2Al1UjjS3_ 00ad03a4'%(sig,body))
r,o=bat.sweep_('00ad03a4',L,600)
if r[o[0]]==0: pad.solve('00ad03a4',L[o[0]])

T0='struct T : Q { u32 z[147]; };\n'+stf('void','fn_00acf90c',['void*','X*','const At*'])+'static inline Q* mk(void* m, X* x, const At* a) { fn_00acf90c(m, x, a); return (Q*)m; }\n'
L=[]
for ct in ('','At() : al(0), b(128), c(64), d(0), e(0) {}'):
 for al in ('if (a.al == 0) a.al = sg.al; Al* al = a.al; ','Al* al = a.al; if (al == 0) al = sg.al; '):
  for nw in ('r = 0; void* m = al->v0(592, 0x10100103, 0, 0); if (m) { fn_00acf90c(m, x, &a); r = (Q*)m; } ','void* m = al->v0(592, 0x10100103, 0, 0); r = m ? mk(m, x, &a) : 0; ','r = 0; void* m = al->v0(592, 0x10100103, 0, 0); if (m) { r = (Q*)m; fn_00acf90c(m, x, &a); } ','void* m = al->v0(592, 0x10100103, 0, 0); if (m) r = mk(m, x, &a); '):
   for t in ('if (r != CMP) { if (r) { r->v0(); al->v1(r, 0x10100103, 0, 0); } EE } ','if (CMP != r) { if (r) { r->v0(); al->v1(r, 0x10100103, 0, 0); } EE } ','if (r != CMP) { if (r) { Q* q = r; q->v0(); al->v1(q, 0x10100103, 0, 0); } EE } '):
    for ee in ('fn_00ac8b04(x); r = 0;','r = 0; fn_00ac8b04(x);'):
     for g in range(6):
      cr=('' if ct else 'a.al = 0; a.b = 128; a.c = 64; a.d = 0; a.e = 0; ')
      C_='fn_00ac96f4(x); At a; %sif (at) a = *at; %s%s%s'%(cr,al,nw,t.replace('CMP','fn_00ac8b04(x)').replace('EE',ee))
      B=['Q* r = 0; if (!fn_00ac7650()) { fn_00adea8c("x"); } else if (likely(fn_00c5eb48(x))) { r = fn_00ac8b04(x); if (r == 0) { C } else r = 0; } return r;',
         'Q* r; if (!fn_00ac7650()) { fn_00adea8c("x"); r = 0; } else if (likely(fn_00c5eb48(x)) && fn_00ac8b04(x) == 0) { C } else r = 0; return r;',
         'Q* r = 0; if (!fn_00ac7650()) { fn_00adea8c("x"); return r; } if (unlikely(!fn_00c5eb48(x))) return r; r = fn_00ac8b04(x); if (r != 0) return 0; C return r;',
         'Q* r = 0; if (!fn_00ac7650()) { fn_00adea8c("x"); goto e; } if (unlikely(!fn_00c5eb48(x)) || fn_00ac8b04(x)) goto e; C e: return r;',
         'Q* r = 0; if (fn_00ac7650()) { if (likely(fn_00c5eb48(x)) && !fn_00ac8b04(x)) { C } } else { fn_00adea8c("x"); } return r;',
         'Q* r = 0; if (!fn_00ac7650()) { fn_00adea8c("x"); goto e; } if (unlikely(!fn_00c5eb48(x))) goto e; r = fn_00ac8b04(x); if (r) { r = 0; goto e; } { C } e: return r;'][g].replace('C ',C_+' ',1)
      if '; goto e; }' in B or 'goto e;' in B: B=B.replace('Q* r = 0;','Q* r = 0; At a; Al* al; void* m;').replace('At a; a','a').replace('Al* al = a.al','al = a.al').replace('void* m = al','m = al').replace('At a; if (at)','if (at)')
      L.append(H.replace('CT',ct)+T0+'Q* f(X* x, const At* at) { %s }\n// as ._Z1fP1XPK2At 00ad0184'%B)
r,o=bat.sweep_('00ad0184',L,1500); open('build/try/z9.cpp','w').write(L[o[0]])
if r[o[0]]==0: pad.solve('00ad0184',L[o[0]])
