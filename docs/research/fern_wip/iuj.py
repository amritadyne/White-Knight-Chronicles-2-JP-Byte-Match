from iu2 import *; import iu4
s=open(S+'/hp/iug.cpp').read(); init('00e7ca30',s)
nsx=re.search(r'if \(!sp\) .*?dst = sp;',s).group(0); g=re.search(r'  void\* gt\(int r, int c\) \{.*?\n',s).group(0)
nk=re.search(r'static inline Ck\* nk\(\) \{.*?\n',s).group(0).rstrip()
N2=[x.replace('Ck* nk()','Ck* nb()') for x in iu4.NK]+['static inline Ck* nb() { Ck* p = (Ck*)TM->gt(11, 32); if (p) p->m_0 = 0; return p; }','static inline Ck* nb() { Ck* const p = (Ck*)TM->gt(11, 32); int& q = p->m_0; q = 0; return p; }','static inline Ck* nb() { Ck* p; p = (Ck*)TM->gt(11, 32); *(int*)(void*)p = 0; return p; }','static inline Ck* nb() { Ck* r; { Ck* p = (Ck*)TM->gt(11, 32); r = p; } r->m_0 = 0; return r; }','static inline Ck* nb() { Ck* p = (Ck*)TM->gt(11, 32); p->ini(); return p; }']
N3=['if (!sp) { sp = nb(); } dst = sp;','if (!sp) { Ck* const q = nb(); sp = q; } dst = sp;','if (!sp) { Ck* q; q = nb(); sp = q; } dst = sp;']
G=[g]+[x.replace(' gt(',' gt(') for x in iu4.G]
J=[]
for a,n in enumerate(N2):
  for b,m in enumerate(N3):
    for c,gg in enumerate(G):
      g2=gg.replace(' gt(',' gu(')
      J.append((s.replace(g,g+g2).replace(nk,nk+'\n'+n.replace('->gt(','->gu(')).replace('struct Ck {','struct Ck { void ini() { m_0 = 0; }',1).replace(nsx,m),(a,b,c)))
ev(J,out='hp/iuj',top=6); raw(open(S+'/hp/iuj.cpp').read(),n=0,m=40)
