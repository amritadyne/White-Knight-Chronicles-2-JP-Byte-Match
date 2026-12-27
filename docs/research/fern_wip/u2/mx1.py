from rr3 import *
import itertools
H='''typedef unsigned long long u64;
struct Ob { u32 m_0; char z[64]; void* m_68; char y[20]; u32 (*m_92)(void*, u32, u16, const u8*, u8, u16, const u16*, u16, u32); char y2[4]; u32 m_100; };
extern "C" { void fn_00a40130(const u8*, u8*); void fn_00a401d8(const u8*, u16*); void fn_00a402dc(const u8*, u32*); void fn_00a4482c(u32); u32 fn_00a49414(u32); void* memcpy(void*, const void*, unsigned); }
'''
DCL='u8 v; u16 cnt; u16 x = 0; u16 c; u16 a; u16 b; u32 v4; u32 w; u8 ids[127]; u8 id[127]; u16 d[1016]; '
def gen(nt='u8',lt='int',ext='int',bt=0,l1=0,vt=0,s2=0,s3=0,cl=0):
    TST=['ids[i] & (u8)(1 << j)','ids[i] & (1 << j)'][bt]
    g8='fn_00a40130(p, &v); p++; '*7 if vt==0 else 'for (int i = 0; i < 7; i++) { fn_00a40130(p, &v); p++; } '
    P1='{ u8 f1 = *p; n = f1 & 0x7f; if (n == 0) return 2; ex = EX; x = 0; p++; if (ex) { fn_00a401d8(p, &x); p += 2; } memcpy(ids, p, n); p += n; for (LT i = 0; i CMP n; i++) for (LT j = 0; j < 8; j++) if (TST) { fn_00a402dc(p, &v4); p += 4; } got = 1; } '.replace('CMP',['<','!='][l1]).replace('EX',['(f1 & 0x80) != 0','f1 >> 7'][s2])
    P2='{ if (!got) { u8 f1 = *p; if (f1 & 0x80) ex = 1; n = f1 & 0x7f; if (n == 0) return 2; x = 0; p++; if (ex) { fn_00a401d8(p, &x); p += 2; } memcpy(ids, p, n); p += n; } for (LT i = 0; i < n; i++) for (LT j = 0; j < 8; j++) if (TST) { fn_00a401d8(p, &a); p += 2; fn_00a401d8(p, &b); p += 2; fn_00a401d8(p, &c); p += 2; } } '
    P3='{ XT e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2; x = 0; p++; if (e3) { fn_00a401d8(p, &x); p += 2; } memcpy(id, p, f1); p += f1; fn_00a401d8(p, &cnt); p += 2; for (LT i = 0; i < cnt; i++) { fn_00a401d8(p, &d[i]); p += 2; } CB }'
    if s3: P3=P3.replace('XT e3 = 0; u8 f1 = *p;','u8 f1 = *p; XT e3 = 0;')
    CB='if (o->m_92) { u32 h = o->m_0; o->m_92(o->m_68, 0, 0, id, f1, x, d, cnt, 11); if (!fn_00a49414(h)) return 52003; }'
    s=H+'u32 f(Ob* o, u32, const u8* p) { '+DCL+'u8 fl = *p++; if (fl & 2) { '+g8+'} if (fl & 4) { fn_00a402dc(p, &w); p += 4; fn_00a4482c(w); } XT got = 0; XT ex = 0; NT n = 0; if (fl & 8) '+P1+'if (fl & 16) '+P2+'if (fl & 32) '+P3+' return 0; }'
    return s.replace('CB',CB).replace('TST',TST).replace('LT',lt).replace('XT',ext).replace('NT',nt)
if __name__=='__main__':
    N=list(itertools.product(('u8','u32'),('int','u32'),('int','bool','u8'),(0,1),(0,1),(0,),(0,1),(0,1))); V=[gen(*n) for n in N]
    r,D=bat.score('00a499a8',V,n=12)
    if min(r)==999: bat.score('00a499a8',V[:1],n=1); print(bat.comp.err)
    o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:9])); bat.show('00a499a8',D[o[0]],3500); open(S+'/u2/last_00a499a8.cpp','w').write(V[o[0]])
