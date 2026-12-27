from alt import *
def vol(s,ms):
  for m in ms: s=re.sub(r'\b%s\b(?=[,;])'%m,m,s,1)
  return s
s=src('00ab3764'); a='int m_612, m_616, m_620, m_624, m_628, m_632;'
V=[s.replace(a,'volatile '+a),s.replace(a,'int m_612; volatile int m_616; int m_620, m_624; volatile int m_628; int m_632;'),s.replace(a,'int m_612; volatile int m_616, m_620, m_624, m_628; int m_632;')]
V+=[v.replace('if (n >= fn_00ab3688(k)) n = fn_00ab3688(k);','n = fn_00ab3688(k) > n ? n : fn_00ab3688(k);') for v in V]
run('00ab3764',V,500)
s=src('00ab1768'); a='int m_612, m_616, m_620, m_624, m_628;'
b='p->m_616 = K; p->m_612 = K; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0;'
pt=re.compile(r'p->m_61\d = p->m_61\d = (\w+); p->m_620 = p->m_624 = p->m_628 = 0;')
pp=re.compile(r'(p->m_61\d = (\w+); p->m_61\d = \w+;|p->m_61\d = p->m_61\d = (\w+);) p->m_62.*?m_62\d = 0;')
V=[]
for t in (s,src('00ab1768')):
  for x in ('p->m_616 = K; p->m_612 = K; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0;','p->m_612 = p->m_616 = K; p->m_620 = 0; p->m_624 = 0; p->m_628 = 0;'):
    u=pp.sub(lambda m:x.replace('K',m[2] or m[3]),t)
    for q in ('volatile int m_612, m_616, m_620, m_624, m_628;','int m_612; volatile int m_616, m_620, m_624, m_628;'): V.append(u.replace(a,q))
  break
V+=[re.sub(r'(p->m_608 = d \+ p->m_560;) (.*?m_628 = 0;)',r'\2 \1',v) for v in V]
run('00ab1768',V,500)
s=src('00ab2160'); V=[]
for f in ('int z[6]; volatile int m_24; Nd* m_28;','int z[6]; volatile int m_24; Nd* volatile m_28;','int z[6]; int m_24; Nd* volatile m_28;'): V.append(s.replace('int z[6]; int m_24; Nd* m_28;',f))
run('00ab2160',V,500)
s=src('00ab48cc'); o='m = (fn_00aab7ac() | m) & ~fn_00aab64c();'
run('00ab48cc',[s.replace(o,x) for x in ('m |= fn_00aab7ac(); m &= ~fn_00aab64c();','int q = fn_00aab7ac() | m; m = q & ~fn_00aab64c();','m = m | fn_00aab7ac(); m = m & ~fn_00aab64c();')],500)
s=src('00ab4bac'); m=re.search(r'if \(p->m_560 > stub_00ab1598\(p\)\) p->m_560 = stub_00ab1598\(p\);',s)
m2='if (p->m_560 > stub_00ab1598(p)) p->m_560 = stub_00ab1598(p);'
print(m2 in s)
I='static inline s64 mn(s64 a, s64 b) { return a > b ? b : a; }\nstatic inline s64 mn2(s64 a, s64 b) { if (a > b) return b; return a; }\nstatic inline s64 mn3(s64 a, s64 b) { return a < b ? a : b; }\ns64 f('
run('00ab4bac',[s.replace('\ns64 f(','\n'+I).replace(m2,x) for x in ('s64 e = stub_00ab1598(p); s64 c = p->m_560; if (c > e) c = e; p->m_560 = c;','p->m_560 = mn(p->m_560, stub_00ab1598(p));','p->m_560 = mn2(p->m_560, stub_00ab1598(p));','p->m_560 = mn3(p->m_560, stub_00ab1598(p));','s64 c = p->m_560; s64 e = stub_00ab1598(p); p->m_560 = c > e ? e : c;')],500)
PU='if (d && n > 0) { *d++ = *s++; n--; }'
SK="while (*s == 92 || *s == 47) s++;"
h='#include "wkc2.h"\nvoid f(const char* s, char* d, int n) { %s }\n// as ._Z1fPKcPci 00ab5204\n'
V=[]
for lp in ('n--; while (*s) {%s} if (d) *d = 0;','for (n--; *s; ) {%s} if (d) *d = *s;','n--; while (*s) {%s} if (d) *d = *s;'):
 V.append(h%(lp%("if (*s == 92 || *s == 47) { P K } else if (*s == 46 && s[1] == 47) { s += 2; K } else if (*s == 46 && s[1] == 46 && s[2] == 47) { P P P K } else { P }")))
 V.append(h%(lp%("switch (*s) { case 92: case 47: P K break; case 46: if (s[1] == 46) { if (s[2] == 47) { P P P K break; } } else if (s[1] == 47) { s += 2; K break; } default: P }")))
 V.append(h%(lp%("if (*s == 92 || *s == 47) { P K continue; } if (*s == 46) { if (s[1] == 46) { if (s[2] == 47) { P P P K continue; } } else if (s[1] == 47) { s += 2; K continue; } } P")))
run('00ab5204',[v.replace(' P',' '+PU).replace(' P',' '+PU).replace('{P','{'+PU).replace(' K',' '+SK) for v in V],700)
