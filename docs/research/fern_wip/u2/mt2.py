from rr3 import *
import itertools
exec(open(S+'/u2/mt1.py').read().split('from rr3 import *')[1].split("B11=")[0])
def bg(b,m):
    B11='q += M; fn_00a401d8(q, &t); q += 2; used += M + 2; if (used < len) { cnt = t; memcpy(d, q, cnt * 2); } else { cnt = 1; d[0] = t; }'.replace('M',m)
    return ['switch (c) { case 11: %s break; case 12: cnt = 1; d[0] = o->m_100; break; case 13: cnt = 1; d[0] = 0xffff; break; }'%B11,'if (c == 12) { cnt = 1; d[0] = o->m_100; } else if (c == 13) { cnt = 1; d[0] = 0xffff; } else if (c == 11) { %s }'%B11][b]
DC=['u8 n = 0; u8 cc; u16 t; u16 x = 0; u8 id[127]; u16 d[1016]; u16 a = 0; u16 cnt = 0; u32 key = 0xffff;','u8 n = 0; u8 cc; u16 x = 0; u16 t; u8 id[127]; u16 d[1016]; u16 a = 0; u16 cnt = 0; u32 key = 0xffff;','u8 n = 0, cc; u16 t, x = 0; u32 key = 0xffff; u16 a = 0, cnt = 0; u8 id[127]; u16 d[1016];']
def gen(a,b,sw,kd,md,dcl,cb=0):
    M='fn_00a401d8(q, &t); a = t; '+SM[a]
    G='u32 used = 2; fn_00a40130(q, &n); q++; if ((s8)n < 0) { fn_00a401d8(q, &x); q += 2; n &= 127; used = 4; } memcpy(id, q, n); '+(md+' m = n; ' if md else '')+bg(b,'m' if md else 'n')
    if sw==0: X='if (c >= 7 && c <= 9) { %s } else if (c >= 11 && c <= 13) { %s } else return 4;'%(M,G)
    else: X='switch (c) { case 7: case 8: case 9: %s break; case 11: case 12: case 13: { %s } break; default: return 4; }'%(M,G)
    return H+'u32 f(Ob* o, int ty, const u8* p, u32 len) { if (ty != 48) return 2; if (len < 2) return 52000; '+DC[dcl]+' fn_00a40130(p, &cc); %s c = cc; const u8* q = p + 1; %s if (o->m_92) { u32 h = o->m_0; o->m_92(o->m_68, key, a, id, n, x, d, cnt, c); if (!fn_00a49414(h)) return 52003; } return 0; }'%(kd,X)
if __name__=='__main__':
    N=list(itertools.product((0,1),(0,1),(0,1),('u32','int','u8'),('u32','u8','int',''),(0,1,2))); V=[gen(*n) for n in N]
    r,D=bat.score('00a49ecc',V)
    if min(r)==999: bat.score('00a49ecc',V[:1],n=1); print(bat.comp.err)
    o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:9])); bat.show('00a49ecc',D[o[0]],3000); open(S+'/u2/last_00a49ecc.cpp','w').write(V[o[0]])
