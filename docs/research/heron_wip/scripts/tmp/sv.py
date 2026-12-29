import sys,itertools,re,os; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu','/tmp/claude-0']; import vary
from multiprocessing import Pool
H='''// for: @A
// flags: -O2 -fno-tree-sink
//BODY
// game
#include "wkc2.h"
struct Hd { u16 tag; u8 cmd; u8 pad; u32 len : 24; u32 x : 8; Hd() {} Hd(int c) { tag = 0xfffe; cmd = c; len = 0; } }; struct Tl { u16 v; Tl() { v = 0xfeff; } }; struct S { void* vt; void* data; };
extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }
#define CPY(d, s, n) __builtin_memcpy(d, s, n)
'''
OPEN='if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end <= d) return 0; '
TAIL='CPY(p, &h, 8); Tl t; u32 y = (u32)e + 2; if (end > (u8*)y) { CPY(q, &t, 2); q = (u8*)y; n += 2; } *cur = q; if (used) *used = n; return 1; '
SIG='extern "C" int fn_@A(S* s, u8* buf, u32 size, u8** cur, u32* used) { '
def sc(s):
    try: return vary.score(s)[0]
    except Exception: return 9
def P4(L):
    with Pool(4) as P: return P.map(sc,L,2)
def best(ad,forms,show=3):
    """forms: list of (tag, extra decls, body)"""
    L=[(H+x+'\n'+SIG+b+'}\n').replace('@A',ad) for _,x,b in forms]; Z=P4(L); r=sorted(zip(Z,range(len(L))))
    print(ad,[(z,forms[i][0]) for z,i in r[:show]],flush=True)
    z,i=r[0]; p='build/heron/uk/%s.cpp'%ad; old=9
    if os.path.exists(p): old=sc(open(p).read())
    if z<9 and z<=old: open(p,'w').write(L[i])
    if z==0: open('build/try/ti/done/%s.cpp'%ad,'w').write(L[i])
    return z
def MIDF(v,src,N,extra='',xn=None):
    N=str(N)
    out=[]
    for z in ('u32 g = (u32)end; u32 z = (u32)d + %s; if (g > z) { %sCPY(d, %s, %s); h.len = %s; q = (u8*)z; e = (u8*)z; l = %s; }'%(N,extra,src,N,N,N),):
        out.append('u8* q; u8* e; u32 n; Hd h(@I); %s q = d; e = d; n = 8; if (v) { u32 l = 0; %s n += l; } '%(v,z))
    return out
RO='if (used) *used = 0; if (!buf || !size || !cur || !*cur) return 0; u8* p = *cur; if (buf > p) return 0; u8* end = buf + size; u8* d = p + 8; if (end < d) return 0; Hd h(0); CPY(&h, p, 8); '
G0='extern u8 g_0152df4d; static inline u32 lim() { return g_0152df4d ? 0x480000 : 0x680000; } static inline u32 mn(u32 a, u32 b) { return a > b ? b : a; }\n'
def RM(i,body,k=0):
    i=str(i)
    A='u8* q; u8* e; u32 n; q = d; e = d; n = 8; '
    L=['{ u32 len = h.len; u32 l = 0; u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z) { if (h.tag == 0xfffe) { if (h.cmd == %s) { if (lim() >= len) { %s } } } q = (u8*)z; e = (u8*)z; l = h.len; } n += l; } ',
       '{ u32 len = h.len; u8* z = d + len; if (end >= z) { if (h.tag == 0xfffe) { if (h.cmd == %s) { if (lim() >= len) { %s } } } q = z; e = z; n = h.len + 8; } } ',
       '{ u32 len = h.len; u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z) { if (h.tag == 0xfffe) { if (h.cmd == %s) { if (lim() >= len) { %s } } } q = (u8*)z; e = (u8*)z; n = h.len + 8; } } ',
       '{ u32 len = h.len; u32 g = (u32)end; u32 z = (u32)d + len; if (g >= z) { if (h.tag == 0xfffe) { if (h.cmd == %s) { if (lim() >= len) { %s } } } n = h.len + 8; q = (u8*)z; e = (u8*)z; } } ']
    A2=A.replace('q = d; e = d;','e = d; q = d;'); A3=A.replace('u8* q; u8* e;','u8* e; u8* q;')
    return [a+x%(i,body) for x in (L[3],L[1]) for a in (A,A2,A3)]
RT=['Tl t; u32 y = (u32)e + 2; if (end >= (u8*)y) { CPY(&t, q, 2); q = (u8*)y; n += 2; } *cur = q; if (used) *used = n; return 1; ','Tl t; u8* y = e + 2; if (end >= y) { CPY(&t, q, 2); q = y; n += 2; } *cur = q; if (used) *used = n; return 1; ']
SIG0=SIG
def rd(ad,i,pre,body,S0=None,arg='',fl=('-O2 -fno-tree-sink',),ext='',show=4):
    global SIG,H
    F=[]
    SIG=SIG0.replace(', u32* used)',', u32* used%s)'%arg)
    if S0: SIG=SIG.replace('S* s','T* s')
    h0=H; res=[]
    L=[];K=[]
    for f in fl:
        for a,m in enumerate(RM(i,body)):
            for b,t in enumerate(RT):
                L.append((H.replace('-O2 -fno-tree-sink',f)+G0+(S0 or '')+ext+'\n'+SIG+RO+pre+m+t+'}\n').replace('@A',ad)); K.append((f[3:],a,b))
    SIG=SIG0
    Z=P4(L); r=sorted(zip(Z,range(len(L)))); print(ad,[(z,K[j]) for z,j in r[:show]],flush=True)
    z,j=r[0]; p='build/heron/uk/%s.cpp'%ad; old=9
    if os.path.exists(p): old=sc(open(p).read())
    if z<9 and z<=old: open(p,'w').write(L[j])
    if z==0: open('build/try/ti/done/%s.cpp'%ad,'w').write(L[j])
    return z
