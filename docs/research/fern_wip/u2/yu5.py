from alt import *
def hz(a): return open(S+'/keep/hz_%s.cpp'%a).read()
import subprocess
s0=open(os.environ['S']+'/u2/yu3.py').read()
exec(s0[:s0.index("s=src('00ab3764')")].replace('from alt import *',''))
PU='if (d && n > 0) { *d++ = *s++; n--; }'
SK="while (*s == 92 || *s == 47) s++;"
h='#include "wkc2.h"\nI void f(const char* s, char* d, int n) { %s }\n// as ._Z1fPKcPci 00ab5204\n'
B="n--; while (*s) { if (*s == 92 || *s == 47) { P K continue; } if (*s == 46) { if (s[1] == 46) { if (s[2] == 47) { Q K continue; } } else if (s[1] == 47) { T K continue; } } P} if (d) *d = 0;"
I='static inline void pu(const char*& s, char*& d, int& n) { if (d && n > 0) { *d++ = *s++; n--; } }\nstatic inline void sk(const char*& s) { while (*s == 92 || *s == 47) s++; }\n'
V=[]
for P in (PU,'pu(s, d, n);'):
 for Q in (PU+' '+PU+' '+PU,'pu(s, d, n); pu(s, d, n); pu(s, d, n);','for (int i = 0; i < 3; i++) '+PU):
  for T in ('s += 2;','s++; s++;'):
   for K in (SK,'sk(s);'):
    b=B.replace(' Q',' @Q').replace(' P',' @P').replace(' K',' @K').replace(' T',' @T')
    for a,c in (('@Q',Q),('@P',P+' '),('@K',K),('@T',T)): b=b.replace(a,c)
    V.append((h%b).replace('I void','void').replace('\nvoid f','\n'+I+'void f'))
run('00ab5204',V,500)
s=src('00ab1768'); pp=re.compile(r'(p->m_61\d = (\w+); p->m_61\d = \w+;|p->m_61\d = p->m_61\d = (\w+);) p->m_62.*?m_62\d = 0;')
u=pp.sub(lambda m:'p->m_616 = K; p->m_612 = K; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0;'.replace('K',m[2] or m[3]),s).replace('int m_612, m_616, m_620, m_624, m_628;','int m_612; volatile int m_616, m_620, m_624, m_628;')
V=[u.replace('s64 lim = fn_00ab15f8(p, e->m_16) - p->m_560; p->m_608 = d + p->m_560; if (n > lim) n = lim;',x) for x in ('s64 lim = fn_00ab15f8(p, e->m_16) - p->m_560; p->m_608 = d + p->m_560; int k = n > lim ? lim : n;','s64 lim = fn_00ab15f8(p, e->m_16) - p->m_560; p->m_608 = d + p->m_560; int k = lim < n ? lim : n;','s64 lim = fn_00ab15f8(p, e->m_16) - p->m_560; p->m_608 = d + p->m_560; int k = n; if (n > lim) k = lim;')]
V=[re.sub(r'p->m_616 = n; p->m_612 = n;','p->m_616 = k; p->m_612 = k;',v,1) for v in V]+[u.replace('int n = stub','s64 n = stub')]
V+=[v.replace('int n = stub','s64 n = stub') for v in V[:3]]
run('00ab1768',V,500)
s=src('00ab2160'); i=s.find('for (int i'); j=s.find('stub_00aac86c(); return 1;'); V=[]
for q in ('volatile int m_24','int m_24'):
 for b in ('for (int i = 0; i < n; i++) { const V4* w = &v[n - i - 1]; X }','for (int i = 0; i < n; i++) { gt(p, &v[n - 1 - i]); }','for (int i = n; i > 0; i--) { gt(p, &v[i - 1]); }','for (int i = n - 1; i >= 0; i--) { Nd* e = al(); e->m_8 = v[i]; e->m_40 = 0; e->m_0 = p->m_664; p->m_664 = e; }'):
  X='Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_24--; g_0153d1d0_.m_28 = e->m_0; e->m_8 = *w; e->m_0 = p->m_664; e->m_40 = 0; p->m_664 = e;'
  Y='g_0153d1d0_.m_24--; Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_28 = e->m_0;'
  for X in (X,X.replace('Nd* e = g_0153d1d0_.m_28; g_0153d1d0_.m_24--; g_0153d1d0_.m_28 = e->m_0;',Y)):
   t=s[:i]+b.replace('X',X)+' '+s[j:]
   t=t.replace('\nint f(','\nstatic inline Nd* al() { %s return e; }\nstatic inline void gt(Pp* p, const V4* w) { %s }\nint f('%(Y,X))
   V.append(t.replace(' int m_24',' '+q))
run('00ab2160',V,500)
