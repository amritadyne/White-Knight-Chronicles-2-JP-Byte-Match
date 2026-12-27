from gg import *
MM="static inline void vmn(hkV& o, const hkV& a, const hkV& b) { o.q = vec_min(a.q, b.q); } static inline void vmx(hkV& o, const hkV& a, const hkV& b) { o.q = vec_max(a.q, b.q); } "
print("MNX=%r"%MM)
MOP="mo=['o.m_0.q = vec_min(o.m_0.q, a.m_0.q); o.m_16.q = vec_max(o.m_16.q, a.m_16.q);','vmn(o.m_0, o.m_0, a.m_0); vmx(o.m_16, o.m_16, a.m_16);','vmn(o.m_0, a.m_0, o.m_0); vmx(o.m_16, a.m_16, o.m_16);','{ V4 y = a.m_0.q; hkV& x = o.m_0; x.q = vec_min(x.q, y); } { hkV& x = o.m_16; x.q = vec_max(x.q, a.m_16.q); }']"
print("MOP=dict(%s)"%MOP)
x=g('00d80ef0').replace("SCC+'","SCC+MNX+'").replace('o.m_0.q = vec_min(o.m_0.q, a.m_0.q); o.m_16.q = vec_max(o.m_16.q, a.m_16.q);','@{mo}')
print(x[:-1]+",**MOP)")
x=g('00dba9b0'); x=opt(x,'lp',['int i = n - 1; do { tp(out[i], t, in[i]); } while (--i >= 0);'])
x=opt(x,'c1',['const Cv* t = b.m_0; const Cv* s = a.m_0; hkV tr[3];','const Cv* s = a.m_0; const Cv* t = b.m_0; hkV tr[3];','const Cv* t = b.m_0; const hkV& ps = a.m_8->col(3); const Cv* s = a.m_0; hkV tr[3];','const hkV& ps = a.m_8->col(3); const Cv* t = b.m_0; const Cv* s = a.m_0; hkV tr[3];'])
x=opt(x,'r',['return e ? 2 : 1;','return 1 + (e != 0);']); print(x)
