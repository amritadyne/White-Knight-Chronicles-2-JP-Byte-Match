from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
z=open('/tmp/claude-0/s/551377546439/scratchpad/hkok/00c90108.cpp').read()
f0=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',z).group(0)
dx0=re.search(r'inline void dx\(.*?(?=void dc\()',z).group(0)
print(f0,dx0)
for a in ('00c8f930','00c90708','00c90408'):
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    fr=re.search(r'virtual void fr\(void\*\* p, .*?\);',s).group(0)
    s2=s.replace(fr,'virtual void fr(void** p, int n, int sz, @T);').replace(f,'@F').replace(dx,'@X')
    out=[]
    for T in ('Cl cl','u32 cl','const Cl cl'):
        for ft in ('Cl','u32','const Cl&','const u32'):
            for dt in ('Cl','u32'):
                for m in (0,1,2,3):
                    g=f0.replace('Cl cl',ft+' cl'); d=dx0.replace('Cl cl',dt+' cl')
                    cs={'Cl cl':'(Cl)cl','u32 cl':'(u32)cl','const Cl cl':'(Cl)cl'}[T]
                    if m&1: g=g.replace('de(p, sz, cl)','de(p, sz, (Cl)cl)').replace('c, sz, cl)','c, sz, %s)'%cs); d=d.replace('de(p, n, cl)','de(p, n, (Cl)cl)').replace('fu(r, p, cl)','fu(r, p, (Cl)cl)')
                    else:
                        if ft=='u32' or dt=='u32' or 'u32' in ft: continue
                    if m&2: g=g.replace('const int sz = m_176[r];','').replace('sz','m_176[r]')
                    out.append(s2.replace('@T',T).replace('@F',g).replace('@X',d))
    print(len(out)); R(a,[(s,out)])
