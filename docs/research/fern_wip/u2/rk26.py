from rf1 import *
import tryd,itertools
s0=open(S+'/u2/rk25.py').read(); exec(s0[s0.index("s0=open"):s0.index("def run(")])
R={'set3':('void set(u32 b, u32 e) { beg = b; end = e; }','g.set(off, e); m_12 = g.beg; g.cur = off;'),'setg':('void set(u32 b, u32 e) { beg = b; end = e; }','g.set(off, e); m_12 = g.gb(); g.cur = off;'),
'all':('','set(off, e);'),'all2':('','set(off, e); m_12 = g.beg; g.cur = off;'),'all3':('','g.beg = off; g.end = e; rw();'),'c':('void set(u32 b, u32 e) { beg = b; end = e; } void sc(u32 c) { cur = c; }','g.set(off, e); m_12 = g.beg; g.sc(off);')}
MT={'all':'void set(u32 b, u32 e) { g.beg = b; g.end = e; m_12 = g.beg; g.cur = b; }','all2':'void set(u32 b, u32 e) { g.beg = b; g.end = e; }','all3':'void rw() { m_12 = g.beg; g.cur = g.beg; }'}
VS=[];NS=[]
for ref in ('const volatile Rf& s','const Rf& s'):
 for k,a in AS.items():
  for sn,(sd,su) in R.items():
   for th in ('','this->g'):
    for z in ('u32 z = s.sz(); if (z > off) {','if (off < s.sz()) { u32 z = s.sz();','u32 z = s.sz(); if (off >= z) return; {'):
     if 'off < s.sz()' in z and 'volatile' in ref: continue
     if th: continue
     hh=h if 'volatile' in ref else h.replace('Sb* p;','Sb* volatile p;')
     if 'volatile' not in ref: hh=hh.replace('const volatile','const').replace('p(0) {}','p(0) {}')
     b=z+' if (!n) n = z - off; u32 e = n + off; if (z < e) { '+TW+' return; } '+a+' '+su+' }'
     cl='struct Rg { u32 cur; volatile u32 beg; u32 end; '+sd+' u32 gb() const { return beg; } };\n'+'struct Bs { Rg g; u32 m_12; Rf r; '+MT.get(sn,'')+' void st(REF, u32 off, u32 n); INL Bs(REF, u32 off, u32 n); };\n'.replace('REF',ref)
     VS.append((hh+cl,b,ref)); NS.append((ref[:14],k,sn,z))
m='RVK2Rfjj'
def go2(addr,mk,sym):
 V=[mk(*x)+'\n// as '+sym.replace('@','VK' if 'vol' in x[2] else 'K')+' '+addr+'\n' for x in VS]
 r=tryd.score(addr,V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(NS[i],'; '.join(r[i][1])[:1300]); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
go2('00b2f5a8',lambda c,b,r:c.replace('INL','')+'void Bs::st(%s, u32 off, u32 n) { %s }'%(r,b),'._ZN2Bs2stER@2Rfjj')
go2('00b2f978',lambda c,b,r:c.replace('INL','')+'inline void Bs::st(%s, u32 off, u32 n) { %s }\nBs::Bs(%s, u32 off, u32 n) { st(s, off, n); }'%(r,b,r),'._ZN2BsC1ER@2Rfjj')
