from rr3 import *
V=[];N=[]
H='''typedef unsigned long long u64;
struct Ob { u32 m_0; char z[64]; void* m_68; char y[20]; u32 (*m_92)(void*, u32, u16, const u8*, u8, u16, const u16*, u16, u32); char y2[4]; u32 m_100; };
extern "C" { void fn_00a40130(const u8*, u8*); void fn_00a401d8(const u8*, u16*); u32 fn_00a49414(u32); void* memcpy(void*, const void*, unsigned); }
'''
SM={0:'switch (c) { case 7: fn_00a401d8(p + 3, &t); key = t; break; case 8: key = o->m_100; break; }',1:'if (c == 7) { fn_00a401d8(p + 3, &t); key = t; } else if (c == 8) key = o->m_100;'}
B11='q += n; fn_00a401d8(q, &t); q += 2; used += n + 2; if (used < len) { cnt = t; memcpy(d, q, cnt * 2); } else { cnt = 1; d[0] = t; }'
BG={0:'switch (c) { case 11: %s break; case 12: cnt = 1; d[0] = o->m_100; break; case 13: cnt = 1; d[0] = 0xffff; break; }'%B11,1:'if (c == 11) { %s } else if (c == 12) { cnt = 1; d[0] = o->m_100; } else if (c == 13) { cnt = 1; d[0] = 0xffff; }'%B11,2:'if (c == 12) { cnt = 1; d[0] = o->m_100; } else if (c == 13) { cnt = 1; d[0] = 0xffff; } else if (c == 11) { %s }'%B11}
for a in (0,1):
 for b in (0,1,2):
  for sw in (0,1,2):
   for ut in ('u32','u8','int','u16'):
    M='fn_00a401d8(q, &t); a = t; '+SM[a]
    G='u32 used = 2; fn_00a40130(q, &n); q++; if ((s8)n < 0) { fn_00a401d8(q, &x); q += 2; n &= 127; used = 4; } memcpy(id, q, n); '.replace('u32 used',ut+' used')+BG[b]
    if sw==0: X='if (c >= 7 && c <= 9) { %s } else if (c >= 11 && c <= 13) { %s } else return 4;'%(M,G)
    elif sw==1: X='switch (c) { case 7: case 8: case 9: %s break; case 11: case 12: case 13: { %s } break; default: return 4; }'%(M,G)
    else: X='if ((c < 7 || c > 9) && (c < 11 || c > 13)) return 4; if (c >= 7 && c <= 9) { %s } else { %s }'%(M,G)
    V.append(H+'u32 f(Ob* o, int ty, const u8* p, u32 len) { if (ty != 48) return 2; if (len < 2) return 52000; u8 n = 0; u8 c; u16 t; u16 x = 0; u8 id[127]; u16 d[1016]; u16 a = 0; u16 cnt = 0; u32 key = 0xffff; fn_00a40130(p, &c); const u8* q = p + 1; %s if (o->m_92) { o->m_92(o->m_68, key, a, id, n, x, d, cnt, c); if (!fn_00a49414(o->m_0)) return 52003; } return 0; }'%X); N.append((a,b,sw,ut))
r,D=bat.score('00a49ecc',V)
if min(r)==999: bat.score('00a49ecc',V[:1],n=1); print(bat.comp.err)
o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:9])); bat.show('00a49ecc',D[o[0]],3500); open(S+'/u2/last_00a49ecc.cpp','w').write(V[o[0]])
