from rr3 import *
V=[];N=[]
H='''typedef unsigned long long u64; struct Ev { u32 a, b, c; };
struct Ob { u32 m_0; char z[64]; u32 m_68; char y[24]; u32 (*m_96)(u32, u16, Ev*, int); };
extern "C" { void fn_00a40130(const u8*, u8*); void fn_00a401d8(const u8*, u16*); void fn_00a402dc(const u8*, u32*); u32 fn_00a49414(u32); void* memset(void*, int, unsigned); void* memcpy(void*, const void*, unsigned); }
'''
for lay in (0,1):
 for ini in (0,1):
  for br in (0,1,2):
   for lp in (0,1):
    for qv in (0,1):
     D='u8 n; u16 base = 0; u8 mask[127]; u16 a[1016]; u16 b[1016]; u16 c[1016]; u32 v[1016]; memset(mask, 0, 127); ' if ini==0 else 'u8 n; u16 base = 0; u8 mask[127] = {0}; u16 a[1016]; u16 b[1016]; u16 c[1016]; u32 v[1016]; '
     D+='memset(v, 0, 4064); memset(a, 0, 2032); memset(b, 0, 2032); memset(c, 0, 2032); '
     if ini and lay: D='u8 n; u16 base = 0; u8 mask[127] = {0}; u32 v[1016] = {0}; u16 a[1016] = {0}; u16 b[1016] = {0}; u16 c[1016] = {0}; '
     cb='if (o->m_96) { Ev ev; ev.a = a[k]; ev.b = b[k]; ev.c = c[k]; o->m_96(o->m_68, i * 8 + j + base, &ev, 1); if (!fn_00a49414(o->m_0)) return 52003; }' if not lay or ini else 'if (o->m_96) { Ev ev = {a[k], b[k], c[k]}; o->m_96(o->m_68, i * 8 + j + base, &ev, 1); if (!fn_00a49414(o->m_0)) return 52003; }'
     X0='fn_00a402dc(q, &v[k]); q += 4;'; X1='fn_00a401d8(q, &a[k]); q += 2; fn_00a401d8(q, &b[k]); q += 2; fn_00a401d8(q, &c[k]); q += 2; '+cb
     Y=['switch (t) { case 0: %s break; case 1: %s break; }'%(X0,X1),'if (t == 0) { %s } else if (t == 1) { %s }'%(X0,X1),'if (t == 1) { %s } else if (t == 0) { %s }'%(X1,X0)][br]
     L=['for (int i = 0; i < n; i++) for (int j = 0; j < 8; j++) if (mask[i] & (1 << j)) { %s k++; }','for (u32 i = 0; i < n; i++) for (int j = 0; j < 8; j++) if (mask[i] & (1 << j)) { %s k++; }'][lp]%Y
     P=['u8 t = *p; const u8* q = p + 1; fn_00a40130(q, &n); q++; if ((s8)n < 0) { fn_00a401d8(q, &base); q += 2; n &= 127; }','u8 t = *p++; fn_00a40130(p, &n); p++; if ((s8)n < 0) { fn_00a401d8(p, &base); p += 2; n &= 127; } const u8* q = p;'][qv]
     V.append(H+'u32 f(Ob* o, u32, const u8* p) { %s int k = 0; %s memcpy(mask, q, n); q += n; %s return 0; }'%(D,P,L)); N.append((lay,ini,br,lp,qv))
r,D=bat.score('00a4c2dc',V)
if min(r)==999: bat.score('00a4c2dc',V[:1],n=1); print(bat.comp.err)
o=sorted(range(len(r)),key=lambda i:r[i]); print([(r[i],)+N[i] for i in o[:12]]); bat.show('00a4c2dc',D[o[0]],3500); open(S+'/u2/last_00a4c2dc.cpp','w').write(V[o[0]])
