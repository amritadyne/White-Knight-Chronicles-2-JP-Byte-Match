from alt2 import R
import re,os
S=os.environ['S']; t=open(S+'/keep/hj_00d14500.cpp').read()
g=re.search(r'Rs Rc::sp\(Rc\* p\) \{.*',t).group(0)
er=re.search(r'\{ (char b\[512\].*?return FAIL_;) \}',g).group(1)
PB='static inline void pb(hkArray<Rc*>& a, Rc* t) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); %s }\nstatic inline void rv(hkArray<Rc*>& a, Rc* const& t) { const int k = ix(a, t); rc(a, k); }\n'
P=[PB%x for x in ['a.m_data[a.m_size++] = t;','a.m_data[a.m_size] = t; a.m_size++;','const int n = a.m_size; a.m_data[n] = t; a.m_size = n + 1;']]
AN=['static inline bool an(Rc* t, Rc* r) { for (; r; r = r->gp()) if (r == t) return true; return false; }\n','static inline bool an(Rc* t, Rc* r) { while (r) { if (r == t) return true; r = r->gp(); } return false; }\n','static inline bool an(const Rc* t, const Rc* p) { for (Rc* r = (Rc*)p; r; r = r->gp()) if (r == t) return true; return false; }\n']
B=['if (an(this, p)) { %s } '%er]
TL=['hkArray<Rc*>& a = m_16->m_32; rc(a, ix(a, this)); pb(p->m_32, this); m_16 = p; return OK_; }','rv(m_16->m_32, this); pb(p->m_32, this); m_16 = p; return OK_; }','rv(m_16->m_32, this); m_16 = p; pb(p->m_32, this); return OK_; }','hkArray<Rc*>& a = m_16->m_32; rc(a, ix(a, this)); m_16 = p; pb(m_16->m_32, this); return OK_; }']
V=[p+a+'Rs Rc::sp(Rc* p) { '+b+x for p in P for a in AN for b in B for x in TL]
loop=re.search(r'for \(Rc\* r = p.*?return FAIL_; \} \} ',g).group(0)
V+=[p+'Rs Rc::sp(Rc* p) { '+loop+x for p in P for x in TL]
R('00d14500',[(g,V)],show=1500)
