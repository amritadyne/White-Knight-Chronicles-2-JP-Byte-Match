from ib5 import *; import itertools
x=open(S+'/hp/ib6.cpp').read()
D='const int n = v.m_4; const float* const p = v.m_0; const int st = v.m_8; m_76 = n;'; assert D in x
import re
parts=['const int n = v.m_4;','const float* const p = v.m_0;','const int st = v.m_8;','m_76 = n;']
DS=[' '.join(q) for q in itertools.permutations(parts) if q.index(parts[0])<q.index(parts[3])]+['const Sv w = v; const int n = w.m_4; const float* const p = w.m_0; const int st = w.m_8; m_76 = n;','const float* p; int n; int st; n = v.m_4; p = v.m_0; st = v.m_8; m_76 = n;','m_76 = v.m_4; const int n = v.m_4; const float* const p = v.m_0; const int st = v.m_8;','m_76 = v.m_4; const int n = m_76; const float* const p = v.m_0; const int st = v.m_8;']
fn=x[x.index('static void cvs('):x.index('\nCx::Cx(')]; print(fn)
sig='static void cvs(const float* p, int st, int n, Ar<FV>& o)'
SG=[sig]
F=[]
b0=fn
F.append(b0.replace('const int pn = (n + 3) & ~3; ','const int pn = (n + 3) & ~3; const int q4 = pn / 4; ').replace('ss(pn / 4)','ss(q4)'))
L=re.search(r'v = \(const float\*\)\(\(const char\*\)v - st\);|const float\* const l = [^;]*;',b0).group(0)
for nl in ('v = (const float*)((const char*)v + -st);','v = (const float*)((char*)v - (long)st);','v = (const float*)((unsigned long)v - st);'): F.append(b0.replace(L,nl if L.startswith('v') else 'const float* const l = '+nl[4:]))
F.append(b0.replace('v = (const float*)((const char*)v + st); }','v = (const float*)((const char*)v + st); } int k = i;') .replace('for (; i < pn; i++)','for (; k < pn; k++)'))
F.append(b0.replace('const float* v = p; int i','int i = 0; const float* v = p; int i_') .replace('int i_; for (i = 0;','for (i = 0;').replace('int i_ = 0; for (;','for (;'))
F.append(b0.replace(sig,'static void cvs(const float* v, int st, int n, Ar<FV>& o)').replace('const float* v = p; ',''))
F.append(b0.replace(sig,'static void cvs(const Sv& s, const float* p, int st, int n, Ar<FV>& o)'))
s=cds('00d8ff90',x,[('d',D,DS),('f',fn,F),('c','cvs(p, st, n, m_64)',['{ Ar<FV>& z = m_64; cvs(p, st, n, z); }'])],secs=80); show(s); raw(s)
