from alt2 import R
import re,os
S=os.environ['S']; t=open(S+'/keep/hj_00d14500.cpp').read()
PB='static inline void pb(hkArray<Rc*>& a, Rc* t) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = t; }\n'
PB2='static inline void pb(hkArray<Rc*>& a, Rc* const& t) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = t; }\n'
IX=re.search(r'static inline int ix\(.*?\) \{',t).group(0)
R('00d14500',[('Rs Rc::sp(Rc* p) {',[PB+'Rs Rc::sp(Rc* p) {',PB2+'Rs Rc::sp(Rc* p) {']),
('p->m_32.pushBack(this);',['pb(p->m_32, this);']),
('for (Rc* r = p; r; r = r->gp()) {',['Rc* r = p; while (r) {','const Rc* r = p; while (r) {']),
('return FAIL_; } }',['return FAIL_; } r = r->gp(); }']),
('hkArray<Rc*>& a = m_16->m_32; rc(a, ix(a, this));',['rv(m_16->m_32, this);']),
('static inline void rc(',['static inline void rv(hkArray<Rc*>& a, Rc* t); static inline void rc(']) if 0 else (IX,[IX])],show=900)
