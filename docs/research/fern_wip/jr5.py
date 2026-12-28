from hv1 import *; from hpre import H
A=H()
T='struct El { int a[6]; }; struct Ls { int a; Ls* m_n; char p[16]; El* m_24; int m_28; int cnt() const { int t = m_28; for (Ls* p = m_n; p; p = p->m_n) t += p->m_28; return t; } Ls* nx() const { return m_n; } El* f(int i); };\nEl* Ls::f(int i) { X }\n// as ._ZN2Ls1fEi 00c93590\n'
B=['int k = i - cnt(); Ls* p = this; do { k += p->m_28; if (k >= 0) return &p->m_24[k]; p = p->m_n; } while (p); return m_24;',
'int k = i - cnt(); long r = k; Ls* p = this; do { r += p->m_28; if (r >= 0) return &p->m_24[r]; p = p->m_n; } while (p); return m_24;',
'int k = i - cnt(); Ls* p = this; do { const int c = p->m_28; k += c; if (k >= 0) return &p->m_24[k]; p = p->nx(); } while (p); return m_24;',
'int k = i - cnt(); Ls* q = this; Ls* p; do { p = q; k += p->m_28; if (k >= 0) return &p->m_24[k]; q = p->m_n; } while (q); return m_24;',
'int k = i - cnt(); Ls& q = *this; for (Ls* p = &q; p; p = p->m_n) { k += p->m_28; if (k >= 0) return &p->m_24[k]; } return m_24;',
'int k = i - cnt(); for (Ls* p = (Ls*)(int)(this); p; p = p->m_n) { k += p->m_28; if (k >= 0) return &p->m_24[k]; } return m_24;',
'int k = i - cnt(); for (long p = (long)this; p; p = (long)((Ls*)p)->m_n) { k += ((Ls*)p)->m_28; if (k >= 0) return &((Ls*)p)->m_24[k]; } return m_24;',
'int k = i - cnt(); Ls* p = this; l: k += p->m_28; if (k >= 0) return &p->m_24[k]; p = p->m_n; if (p) goto l; return m_24;']
go('00c93590',A+T,[(str(k),('{ X }','{ '+x+' }')) for k,x in enumerate(B)],sh=0)
