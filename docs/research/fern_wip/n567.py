import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n565 import *
A=lambda s:s.replace('_A','_'+a)
CALL='m_16 = mk(l.gf(), (u16*)0, @W); m_20 = mk(l.gt(), (u16*)0, @W);'
SA_='struct Cv_A { void* a; int b; };'
FN={'y':'static inline u16* mkF(const char* p) { return mk(p, (u16*)0, mcv()); }|m_16 = mkF(l.gf()); m_20 = mkF(l.gt());',
'q':'static inline u16* mkF(const Lc_A* q, char* Lc_A::* f) { return mk(q->*f, (u16*)0, mcv()); }|m_16 = mkF(l.gl(), &Lc_A::d); m_20 = mkF(l.gl(), &Lc_A::e);',
'r':'static inline u16* mkF(char* const& p) { return mk(p, (u16*)0, mcv()); }|m_16 = mkF(l.gl()->d); m_20 = mkF(l.gl()->e);',
's':'static inline u16* mkF(char* const& p) { Cv_A c = mcv(); return mk(p, (u16*)0, c); }|m_16 = mkF(l.gl()->d); m_20 = mkF(l.gl()->e);',
'u':'static inline const char* ld(char* const& p) { return p; } |{ char* const& p1 = l.gl()->d; m_16 = mk(p1, (u16*)0, mcv()); } { char* const& p1 = l.gl()->e; m_20 = mk(p1, (u16*)0, mcv()); }'}
CX=dict(CV2); 
CX['g']=(SA_,'static inline Cv_A mcv() { static const Cv_A z = {0, 0}; Cv_A c = z; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }')
CX['h']=('struct Cv_A { void* a; int b; Cv_A() : a(0), b(0) {} void set() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } };','static inline Cv_A mcv() { Cv_A c; c.set(); return c; }')
CX['i']=('struct Cv_A { void* a; int b; Cv_A(void* x = 0, int y = 0) { a = x; b = y; } };','static inline Cv_A mcv() { Cv_A c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }')
CX['j']=(SA_,'static inline Cv_A mcv() { Cv_A c = Cv_A(); c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }')
W8={'0':'m_8 = mkc(p->b, (char*)0, @V);','1':'m_8 = mkc(p->b, (char*)0, l.gv());','2':'m_8 = mkcF(p->b);'}
WT={'0':'','1':'t'}
J=[]
for (cn,(sa,c)),(fn,f),(wn,w) in itertools.product(CX.items(),FN.items(),W8.items()):
  h,cl=f.split('|')
  CV2['*']=(sa,c); t=mkt('*','0','0',M4[0],0,1,'@W')
  t=t.replace(CALL,A(cl)); assert A(cl) in t
  x='m_8 = mkc(p->b, (char*)0, @W);'; assert x in t
  t=t.replace(x,w.replace('@V','@W'))
  t=t.replace(A('struct Np_A :'),A(h+'\nstatic inline char* mkcF(const char* p) { return mkc(p, (char*)0, mcv()); }\nstruct Np_A :')).replace('@W','mcv()')
  J.append((t,cn+fn+wn))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); print([(z[1][:200],J[z[2]][1]) for z in r if z[0]>9000][:3]); open(S+'/npc.cpp','w').write(J[r[0][2]][0])
