import sys; sys.argv=['x','1']
from swd import *; from concurrent.futures import ThreadPoolExecutor
T=bat.target('0022fb8c'); s0=open(S+'/y1.cpp').read()
D='static inline u32 maxv(const u32& a, const u32& b);'; F='static inline u32 maxv(const u32& a, const u32& b) { return a < b ? b : a; }'; assert D in s0 and F in s0
sg={'rr':'const u32& a, const u32& b','rv':'const u32& a, u32 b','vr':'u32 a, const u32& b','vv':'u32 a, u32 b','r16':'const u16& a, const u32& b'}
bd={'gt':'return a > b ? a : b;','lt':'return a < b ? b : a;','ge':'return a >= b ? a : b;','le':'return a <= b ? b : a;','if':'if (a > b) return a; return b;','if2':'u32 r = b; if (a > r) r = a; return r;','if3':'u32 r = b; if (a > b) r = a; return r;','if4':'if (b < a) return a; return b;','lt2':'return b < a ? a : b;'}
ca={'cb':'maxv(used.count, 90)','bc':'maxv(90, used.count)'}
import itertools; J=list(itertools.product(sg,bd,ca,('u32','const u32&')))
C=re.search(r'grow\((maxv\([^;]*\))\);',s0).group(1); print(C,s0.count('maxv('))
def g(k):
    a,b,c,rt=k; pre='static inline %s maxv(%s)'%(rt,sg[a]); s=s0.replace(D,pre+';').replace(F,pre+' { '+bd[b]+' }')
    s=re.sub(r'maxv\((90|n), ((?:s->)?used.count)\)|maxv\(((?:s->)?used.count), (90|n)\)',lambda m:('maxv(%s, %s)'%((m[2] or m[3]),(m[1] or m[4]))) if c=='cb' else 'maxv(%s, %s)'%((m[1] or m[4]),(m[2] or m[3])),s)
    r=compf('0022fb8c',J.index(k),s,['-O2'])
    if r=='x': return 9999,0,k
    return bat.sc(T,r[1]),len(r[1]),k,s
with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,J))
for z in Z:
    if z[0]<9999: print(z[0],z[1],"-".join(z[2]))
open(S+'/y3.cpp','w').write(Z[0][3])
