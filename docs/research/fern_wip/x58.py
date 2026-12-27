from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
z=open(K%'00c90108').read()
f0=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?l\.put\(p\); \}',z).group(0)
dx0=re.search(r'inline void dx\(.*?(?=void dc\()',z).group(0)
fr='virtual void fr(void** p, int n, int sz, Cl cl);'
FR=['virtual void fr(void** p, %s n, %s sz, %s cl);'%x for x in itertools.product(('int','long long'),('int','long long'),('Cl','int','u64'))]
NR=0
for a in ('00c90108','00c8f930','00c90708','00c90408'):
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?l\.put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    R(a,[(fr,FR),(f,[f0]),(dx,[dx0])][:1 if a=='00c90108' else 3])
