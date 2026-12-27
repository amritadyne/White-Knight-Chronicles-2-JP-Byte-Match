from rr3 import *
import itertools
exec(open(S+'/u2/hp1.py').read().split("for lay in")[0].split("from rr3 import *")[1])
dc={'v':'u32 v[1016]','a':'u16 a[1016]','b':'u16 b[1016]','c':'u16 c[1016]'}
for od in ('vabc','cbav','vcba','abcv'):
 for mi in range(4):
  for bt in range(3):
   for zi in (0,1):
    D='u8 n; u16 base = 0; '
    ms=['u8 mask[127] = {0}; ','u8 mask[127]; __builtin_memset(mask, 0, 127); ','struct Mk { u8 m[127]; } mk = {{0}}; u8* mask = mk.m; ','u8 mask[127] __attribute__((aligned(16))) = {0}; '][mi]
    if zi==0: D+=ms+' '.join(dc[x]+';' for x in od)+' memset(v, 0, 4064); memset(a, 0, 2032); memset(b, 0, 2032); memset(c, 0, 2032); '
    else: D+=ms+' '.join(dc[x]+' = {0};' for x in od)
    cb='if (o->m_96) { Ev ev; ev.a = a[k]; ev.b = b[k]; ev.c = c[k]; o->m_96(o->m_68, i * 8 + j + base, &ev, 1); if (!fn_00a49414(o->m_0)) return 52003; }'
    X0='fn_00a402dc(q, &v[k]); q += 4;'; X1='fn_00a401d8(q, &a[k]); q += 2; fn_00a401d8(q, &b[k]); q += 2; fn_00a401d8(q, &c[k]); q += 2; '+cb
    B=['if (mask[i] & (1 << j))','int bit = 1 << j; if (bit & mask[i])','if ((1 << j) & (int)mask[i])'][bt]
    V.append(H+'u32 f(Ob* o, u32, const u8* p) { %s int k = 0; u8 t = *p; const u8* q = p + 1; fn_00a40130(q, &n); q++; if ((s8)n < 0) { fn_00a401d8(q, &base); q += 2; n &= 127; } memcpy(mask, q, n); q += n; for (u32 i = 0; i < n; i++) for (int j = 0; j < 8; j++) { %s { if (t == 0) { %s } else if (t == 1) { %s } k++; } } return 0; }'%(D,B,X0,X1)); N.append((od,mi,bt,zi))
r,D=bat.score('00a4c2dc',V)
if min(r)==999: bat.score('00a4c2dc',V[:1],n=1); print(bat.comp.err)
o=sorted(range(len(r)),key=lambda i:r[i]); print([(r[i],)+N[i] for i in o[:12]]); bat.show('00a4c2dc',D[o[0]],2500); open(S+'/u2/last_00a4c2dc.cpp','w').write(V[o[0]])
