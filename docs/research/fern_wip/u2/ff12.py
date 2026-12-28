import sys; sys.argv=['x','1']
from swd import *; from concurrent.futures import ThreadPoolExecutor
import itertools
s0=open(S+'/fam_0022fb8c_009.cpp').read(); T=bat.target('0022fb8c')
CL='if (n < this->n()) n = this->n();'; i=s0.index('    if (s->size < 90) { u32 n9'); j=s0.index('\n',i); assert CL in s0
inn=[CL,'','if (n < used.count) n = used.count;','if (used.count > n) n = used.count;','u32 c = used.count; if (n < c) n = c;','n = maxv(n, used.count);']
B='    if (s->size < 90) { %s if (s->size < 90) return 0; }'
D=['s->grow(90);','u32 c = s->n(); u32 m = 90; if (c > m) m = c; s->grow(m);','u32 m = 90; if (s->used.count > m) m = s->n(); s->grow(m);','u32 m = 90; if (m < s->n()) m = s->n(); s->grow(m);','u32 m = 90; if (s->n() > m) m = s->used.count; s->grow(m);','int m = 90; if (s->n() > m) m = s->n(); s->grow(m);','u16 m = 90; if (s->used.count > m) m = s->used.count; s->grow(m);','const u16 k = 90; const u16& m = k < s->used.count ? s->used.count : k; s->grow(m);','u16 k = 90; const u16* m = &k; if (s->used.count > k) m = &s->used.count; s->grow(*m);','u32 k = 90; u32 c = s->used.count; const u32* m = &k; if (c > k) m = &c; s->grow(*m);','s->grow(s->used.count > 90 ? s->used.count : 90);','s->grow(s->used.count > 90 ? (u32)s->used.count : 90u);','int c = s->used.count; int m = 90; if (c > m) m = c; s->grow(m);','u32 m = 90; if (s->used.count > 90) m = s->used.count; s->grow(m);','if (s->used.count > 90) s->grow(s->used.count); else s->grow(90);','u32 m; if (s->used.count > 90) m = s->used.count; else m = 90; s->grow(m);','int m = 90; if (s->used.count > (u32)m) m = s->used.count; s->grow(m);','s16 m = 90; if (s->used.count > m) m = s->used.count; s->grow(m);','u32 m = 90; if (m < *(volatile u16*)&s->used.count) m = s->used.count; s->grow(m);','s->reserve3(90);']
s0=s0.replace('    int reserve(u32 n)','    void reserve3(u32 n) { u32 m = n; if (used.count > m) m = used.count; grow(m); }\n    int reserve(u32 n)',1)
J=list(itertools.product(range(len(inn)),range(len(D))))
def g(k):
    s=s0.replace(s0[s0.index('    if (s->size < 90) { u32 n9'):s0.index('\n',s0.index('    if (s->size < 90) { u32 n9'))],B%D[k[1]]).replace(CL,inn[k[0]])
    r=compf('0022fb8c',J.index(k),s,['-O2','-fno-exceptions']); return (9999,0,k) if r=='x' else (bat.sc(T,r[1]),len(r[1]),k,s)
with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,J))
for z in Z[:10]: print(z[:3])
open(S+'/y5.cpp','w').write(Z[0][3]); print(sum(z[0]==9999 for z in Z),ERR[-1:])
