from mx1 import *
import mx1
mx1.DCL='u8 v; u32 w; u32 v4; u16 b; u16 a; u16 c; u16 x = 0; u16 cnt; u8 ids[127]; u8 id[127]; u16 d[1016]; '
def g2(c1,c2,p3,cn,xi,cb):
    s=gen('u8','u32','int',0,0)
    s=s.replace('for (u32 i = 0; i < n; i++)',c1,1).replace('for (u32 i = 0; i < n; i++)',c2,1)
    i=s.index('if (fl & 32)'); h,q=s[:i],s[i:]
    q=q.replace('{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2;',p3)
    q=q.replace('for (u32 i = 0; i < cnt; i++)',cn)
    if xi: h=h.replace('u16 x = 0;','u16 x;').replace('u8 fl = *p++;',['','x = 0; u8 fl = *p++;','u8 fl = *p++; x = 0;'][xi])
    if 'u32 m' in p3: q=q.replace('memcpy(id, p, f1); p += f1','memcpy(id, p, m); p += m').replace('id, f1, x','id, m, x')
    if cb: q=q.replace('x, d, cnt, 11','x, d, k, 11').replace('fn_00a401d8(p, &cnt); p += 2;','fn_00a401d8(p, &cnt); p += 2; u16 k = cnt;')
    return h+q
if __name__=='__main__':
    C1=['for (int i = 0; i != n; i++)','for (int i = 0; i < n; i++)','for (u32 i = 0; i != n; i++)']
    C2=['for (u32 i = 0; n > i; i++)','for (u32 i = 0; i < n; i++)','for (u32 i = 0; i < (u32)n; i++)']
    P3=['{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2;','{ int e3 = 0; u32 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } u32 m = (u8)f1; if (m == 0) return 2;','{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } u32 m = f1; if (m == 0) return 2;','{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2; u32 m = f1; ']
    CN=['for (u32 i = 0; i < cnt; i++)','for (int i = 0; i < cnt; i++)','for (u16 i = 0; i < cnt; i++)','for (u32 i = 0; cnt > i; i++)']
    N=list(itertools.product(range(3),range(3),range(4),range(4),(0,1,2),(0,))); V=[g2(C1[a],C2[b],P3[c],CN[d],e,f) for a,b,c,d,e,f in N]
    r,D=bat.score('00a499a8',V,n=12)
    if min(r)==999: bat.score('00a499a8',V[:1],n=1); print(bat.comp.err)
    o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:6])); bat.show('00a499a8',D[o[0]],3500); open(S+'/u2/last_00a499a8.cpp','w').write(V[o[0]])
