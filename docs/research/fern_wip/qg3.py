import qg2
from qg2 import *
qg2.h=qg2.h.replace('static inline const char* gn(const Nm& n) { return *n.s ? n.s : 0; }','static inline const char* gn(const Nm& n) { @GN }')
o1['GN']=['u32 s = (u32)n.s; u32 r = 0; if (*(const u8*)s != 0) r = s; return (const char*)r;','const char* r = 0; if (*n.s) r = n.s; return r;','if (*n.s) return n.s; return 0;','const char* s = n.s; const char* r = 0; if (*(const u8*)s) r = s; return r;','return *n.s ? n.s : 0;']
o1['TL']=['Md_tw* w2 = (Md_tw*)m; if (w2->er == 0x80010701) w2->er = 0;','if (((volatile Md*)m)->er == 0x80010701) m->er = 0;','if (m->er == 0x80010701) m->er = 0;','if (((Md_tw*)o->m)->er == 0x80010701) o->m->er = 0;','if (*(volatile u32*)&m->er == 0x80010701) m->er = 0;']
o1['MZ']=['Md* m1 = m;','Md_tw* m1 = (Md_tw*)m;']
o1['ZZ']=['m->er = 0;','((Md_tw*)m)->er = 0;','m->er = (u32)m->a;']
o1['CD']=['t == m->a','m->a == t','(void*)t == (void*)m->a','(u32)t == (u32)m->a','(T_tw*)t == (T_tw*)m->a']
o1['TY']=['u32 ty','int ty']
def g3(c):
    q=qg2.h
    x=qg2.g2(c)
    x=x.replace('@GN',c['GN']).replace('m->er = 0; break;',c['ZZ']+' break;').replace('{ m->er = 0; } else { if (likely','{ '+c['ZZ']+' } else { if (likely').replace('u32 ty; u32 er',c['TY']+'; u32 er')
    return x
if __name__=='__main__': desc(a,o1,g3,105)
