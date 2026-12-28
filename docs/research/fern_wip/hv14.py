from hv11 import *
init('00de6108',base)
v=[x for x in V if x[0]=='200'][0]; c0=rp(*v[1:])(base)
c1=rp(('struct CL : Cv, Ct { float m_24;','struct CB : Cv, Ct { CB(int t, float r) : Cv(t, r) {} }; struct CL : CB { float m_24;'),(': Cv(22, 0.0f)',': CB(22, 0.0f)'))(c0)
i=c0.index('{ m_24 = 0.05f; ')+16; j=c0.index(' }\n// as'); BODY=c0[i:j]
k1=BODY.index('m_64 = true;'); SET,REST=BODY[:k1],BODY[k1+12:]
D='CL(const Cv* const* p, int n);'
V=[]
def mk(n,decl,body): V.append((n,(D,decl+' '+D),(BODY,body)))
mk('A','void in(const Cv* const* p, int n) { %s }'%BODY,'in(p, n);')
mk('B','void in(const Cv* const* p, int n) { %s m_64 = true; } void up() { %s }'%(SET,REST),'in(p, n); up();')
mk('C','void in(const Cv* const* p, int n) { %s } void up() { %s }'%(SET,REST),'in(p, n); m_64 = true; up();')
mk('D','void up() { %s }'%REST,SET+' m_64 = true; up();')
mk('E','void up() { %s } void in(const Cv* const* p, int n) { %s m_64 = true; up(); }'%(REST,SET),'in(p, n);')
mk('F','void up() { m_64 = true; %s } void in(const Cv* const* p, int n) { %s up(); }'%(REST,SET),'in(p, n);')
mk('H','void in(const Cv* const* q, int k) { %s } void up() { m_64 = true; %s }'%(SET.replace('p[i]','q[i]').replace('p[0]','q[0]').replace('(n)','(k)').replace('< n','< k'),REST),'in(p, n); up();')
R=[]
for t,nm in ((c0,'0'),(c1,'b')):
  for v in V:
    try: R.append((rp(*v[1:])(t),nm+v[0]))
    except KeyError as e: print(e)
ev(R,out='hp/v14',top=16); s=open(S+'/hp/v14.cpp').read(); show(s,w=170); raw(s,n=0,m=40)
