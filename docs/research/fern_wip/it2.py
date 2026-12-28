from it1 import *
t=t.replace('m_44, m_48_, m_4c; Ph* m_48; u32 pad_; float m_50;','m_44; Ph* m_48; float m_4c, m_50;').replace('virtual void a2(); };','virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); };').replace('virtual ~Px(); virtual void a0();','virtual ~Px(); virtual void p1(); virtual void p2(); virtual void a0();')
rf=re.search(r'inline void Px::rfl.*?\n',t).group(0)
RF=['inline void Px::rfl() { Ar<Bo*>& A = m_8c; for (int i = 0; i < A.n; i++) A[i]->rl(this); A.n = 0; Ar<Pt*>& B = m_98; for (int i = 0; i < B.n; i++) B[i]->rl(this); B.n = 0; }\n','inline void Px::rfl() { for (int i = 0; i < m_8c.size(); i++) m_8c[i]->rl(this); m_8c.ss0(); for (int i = 0; i < m_98.size(); i++) m_98[i]->rl(this); m_98.ss0(); }\n']
ha='for (int i = 0; i < m_78.n; i++) if (m_78.d[i].k == k) return true; return false;'
HA=['const Ar<Pr>& q = m_78; for (int i = 0; i < q.n; i++) if (q.d[i].k == k) return true; return false;','const Ar<Pr>& q = m_78; for (int i = 0; i < q.size(); i++) if (q[i].k == k) return true; return false;','return fk(m_78, k) >= 0;']
nm='{ V4 u = c.m_30.q; const V4 z = {0,0,0,0}; m_40.q = vec_madd(u, vec_splat(isq(dt3(u, u)), 0), z); }'; assert nm in t and ha in t
NM=['{ const V4 z = {0,0,0,0}; m_40.q = c.m_30.q; m_40.q = vec_madd(m_40.q, vec_splat(isq(dt3(m_40.q, m_40.q)), 0), z); }','m_40.nz(c.m_30);','m_40 = c.m_30; m_40.n3();','{ hkV q; q.q = c.m_30.q; q.n3(); m_40 = q; }','m_40.nz2(c.m_30);']
P0='struct Pr {'
t=t.replace(P0,P0,1).replace('struct hkV { V4 q;','struct hkV; ',0)
t=t.replace('void ss(int k) {','void ss0() { n = 0; } void ss(int k) {',1).replace('struct Wrl','static inline int fk(const Ar<Pr>& a, u32 k) { for (int i = 0; i < a.n; i++) if (a.d[i].k == k) return i; return -1; }\nstruct Wrl')
i=t.index('struct hkV {'); j=t.index('\n',i); hv=t[i:j+1]; t=t.replace(hv,'')
hv2=hv.replace('void zero()','void n3() { const V4 z = {0,0,0,0}; q = vec_madd(q, vec_splat(isq(dt3(q, q)), 0), z); } void nz(const hkV& o) { const V4 z = {0,0,0,0}; V4 u = o.q; q = vec_madd(u, vec_splat(isq(dt3(u, u)), 0), z); } void nz2(const hkV& o) { const V4 z = {0,0,0,0}; q = vec_madd(o.q, vec_splat(isq(dt3(o.q, o.q)), 0), z); } void zero()')
t=t.replace('struct Pr {',hv2+'struct Pr {',1)
if __name__=='__main__':
  s=cds('00efabf0',t,[('rf',rf,RF),('ha',ha,HA),('nm',nm,NM)],secs=60,out='hp/it2'); show(s,w=170); raw(s,n=0,m=60)
