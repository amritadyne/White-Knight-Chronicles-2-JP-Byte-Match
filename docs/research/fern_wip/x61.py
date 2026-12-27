from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
z=open('/tmp/claude-0/s/551377546439/scratchpad/hkok/00c90108.cpp').read()
f0=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',z).group(0)
dx0=re.search(r'inline void dx\(.*?(?=void dc\()',z).group(0)
for a in ('00c8f930','00c90708','00c90408'):
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    fr=re.search(r'virtual void fr\(void\*\* p, .*?\);',s).group(0)
    de='virtual void de(void* p, int n, Cl cl);'
    s2=s.replace(fr,'virtual void fr(void** p, int n, int sz, @T);').replace(de,'virtual void de(void* p, int n, @U);').replace(f,'@F').replace(dx,'@X')
    out=[]
    for T in ('Cl','u32','int'):
      for U in ('Cl','u32'):
        for ft in ('Cl','u32','int'):
            for dt in ('Cl','u32','int'):
                g=f0.replace('Cl cl',ft+' cl'); d=dx0.replace('Cl cl',dt+' cl')
                g=g.replace('de(p, sz, cl)','de(p, sz, (%s)cl)'%U).replace('c, sz, cl)','c, sz, (%s)cl)'%T); d=d.replace('de(p, n, cl)','de(p, n, (%s)cl)'%U).replace('fu(r, p, cl)','fu(r, p, (%s)cl)'%ft)
                t=s2.replace('@T',T).replace('@U',U).replace('@F',g).replace('@X',d)
                t=re.sub(r'dx\((\w+), ([^,;]*), (h->m_8|cl)\);',r'dx(\1, \2, (%s)\3);'%dt,t)
                if a=='00c8f930':
                    for o,m in (('Cl','2Cl'),('int','i'),('u32','j')): 
                        out.append(t.replace('void dc(void* p, int n, Cl cl)','void dc(void* p, int n, %s cl)'%o).replace('Tm::dc(void* p, int n, Cl cl)','Tm::dc(void* p, int n, %s cl)'%o).replace('dcEPvi2Cl','dcEPvi'+m))
                else: out.append(t)
    print(len(out)); R(a,[(s,out)])
