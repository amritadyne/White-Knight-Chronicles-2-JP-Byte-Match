from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00e75568').read()
s2=re.sub(r'd->rg\(a, (\d), (\d)\)',r'rg(d, a, \1, \2)',s)
s2=re.sub(r'(struct Di \{.*?\};)',r'\1 void rg(Di* d, const Ag& a, int t, int u) __asm__("fn_00d7ad00");',s2,1)
s3=s2.replace('void rg(Di* d, const Ag& a,','void rg(Di* d, Ag& a,')
i=re.search(r'Ag\(\) \{ (.*?) \}',s).group(1)
L=['m_%d = 0;'%k for k in (8,12,16,20,40)]
out=[]
for t in (s,s2,s3):
  for bl in ('m_50 = false; m_49 = false; ','m_49 = false; m_50 = false; '):
    for p in (('20','40','8','12','16'),('8','12','16','20','40'),('40','20','8','12','16'),('16','20','40','8','12'),('20','40','16','12','8'),('20','40','8','16','12'),('8','12','16','40','20')):
        out.append(t.replace(i,bl+' '.join('m_%s = 0;'%k for k in p)))
R('00e75568',[(s,out)])
s=open(K%'00d8bec8').read()
lp=re.search(r'int k = n - 1; hkV\* p = .*?while \(k >= 0\);',s).group(0)
sg='void Ct::gv(const void* i, int n, hkV* v) const {'
R('00d8bec8',[(lp,['int k = n - 1; v += k; do { hkV& w = *v; v--; tp(w, t, w); k--; } while (k >= 0);','int k = n - 1; v += n; v--; do { hkV& w = *v; v--; tp(w, t, w); k--; } while (k >= 0);','v = v + n - 1; int k = n - 1; do { hkV& w = *v; v--; tp(w, t, w); k--; } while (k >= 0);','int k = n - 1; hkV* p = &v[k]; do { hkV& w = *p--; tp(w, t, w); } while (--k >= 0);','int k = n - 2; hkV* p = v + n - 1; do { hkV& w = *p--; tp(w, t, w); } while (k-- >= 0);','for (int k = n - 1; k >= 0; --k) { hkV& w = v[k]; tp(w, t, w); }','hkV* p = v + n - 1; int k = n - 1; do { tp(*p, t, *p); p--; k--; } while (k >= 0);']),('const Tr t = m_32;',['const Tr& m = m_32; const Tr t(m);','Tr t(m_32);'])],show=1800)
