from mx2 import *
import mx1
mx1.DCL='u8 v; u32 v4; u32 w; u16 b; u16 a; u16 c; u16 x = 0; u16 cnt; u8 ids[127]; u8 id[127]; u16 d[1016]; '
base=g2('for (int i = 0; i != n; i++)','for (u32 i = 0; n > i; i++)','{ int e3 = 0; u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2;','for (int i = 0; i < cnt; i++)',0,0)
i3=base.index('if (fl & 32)'); A,B=base[:i3],base[i3:]; i2=A.index('if (fl & 16)'); i1=A.index('if (fl & 8)'); 
HD,A1,A2=A[:i1],A[i1:i2],A[i2:]
def q1(s): # separate pointer variable
    return s.replace('p++; if (ex) { fn_00a401d8(p, &x); p += 2; } memcpy(ids, p, n); p += n;','const u8* q = p + 1; if (ex) { fn_00a401d8(q, &x); q += 2; } memcpy(ids, q, n); p = q + n;')
A1L=[A1,q1(A1)]; A2L=[A2,q1(A2)]
def b3(s,k):
    s=s.replace('p++; if (e3) { fn_00a401d8(p, &x); p += 2; }','const u8* q = p + 1; if (e3) { fn_00a401d8(q, &x); q += 2; }').replace('memcpy(id, p, f1); p += f1; fn_00a401d8(p, &cnt); p += 2;','memcpy(id, q, f1); q += f1; fn_00a401d8(q, &cnt); q += 2;').replace('fn_00a401d8(p, &d[i]); p += 2;','fn_00a401d8(q, &d[i]); q += 2;')
    if k: s=s.replace('memcpy(id, q, f1); q += f1;',['','u32 m = f1; memcpy(id, q, m); q += m;','int m = f1; memcpy(id, q, m); q += m;','u64 m = f1; memcpy(id, q, m); q += m;'][k]).replace('id, f1, x','id, m, x')
    return s
BL=[B]+[b3(B,k) for k in range(4)]
CN=['for (int i = 0; i < cnt; i++)','for (int i = 0; cnt > i; i++)','for (u32 i = 0; cnt > i; i++)','u16* o2 = d; for (u32 i = 0; cnt > i; i++)']
if __name__=='__main__':
    N=list(itertools.product((0,1),(0,1),range(5),range(4),(0,1))); V=[]
    for a,b,c,d,e in N:
        s=HD+A1L[a]+A2L[b]+BL[c].replace(CN[0],CN[d]); 
        if d==3: s=s.replace('&d[i])','o2++)')
        if e: s=s.replace('const u8* p) {','const u8* p0) { const u8* p = p0;')
        V.append(s)
    r,D=bat.score('00a499a8',V,n=12)
    if min(r)==999: bat.score('00a499a8',V[:1],n=1); print(bat.comp.err)
    o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:6])); bat.show('00a499a8',D[o[0]],3500); open(S+'/u2/last_00a499a8.cpp','w').write(V[o[0]])
