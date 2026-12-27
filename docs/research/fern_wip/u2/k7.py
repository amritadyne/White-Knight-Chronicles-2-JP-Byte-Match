import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/k6.py').read()
T6=t; exec(t[:t.index("H='extern int g_0141c3d0_[]")]); t=T6
def seg(a,b): return t[t.index(a):t.index(b)]
exec(t[t.index("H='extern int g_0141c3d0_[]"):t.index("B='int h")])
c='fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileutil.c", 173, "failed to open file (%s,%d)\\n", n, h);'
O=['int r = -1; int h = fn_00ab45b8(n, 21); if (h < 0) { if (g_0141c3d0_[0] & 1) %s return r; } fn_00ab4d50(h, 0, 2); r = fn_00ab4800(h, b, z); fn_00ab2c48(h); return r;'%c,
'int h = fn_00ab45b8(n, 21); if (h < 0) { if (g_0141c3d0_[0] & 1) %s return -1; } fn_00ab4d50(h, 0, 2); int r = fn_00ab4800(h, b, z); fn_00ab2c48(h); return r;'%c,
'int h; int r; h = fn_00ab45b8(n, 21); if (h < 0) { r = -1; if (g_0141c3d0_[0] & 1) %s } else { fn_00ab4d50(h, 0, 2); r = fn_00ab4800(h, b, z); fn_00ab2c48(h); } return r;'%c,
'int h, r; if ((h = fn_00ab45b8(n, 21)) >= 0) { fn_00ab4d50(h, 0, 2); r = fn_00ab4800(h, b, z); fn_00ab2c48(h); return r; } if (g_0141c3d0_[0] & 1) %s return -1;'%c,
'int h = fn_00ab45b8(n, 21), r = -1; if (h >= 0) { fn_00ab4d50(h, 0, 2); r = fn_00ab4800(h, b, z); fn_00ab2c48(h); } else { if (g_0141c3d0_[0] & 1) %s } return r;'%c]
E('00ab6260','const char* n, void* b, int z','PKcPvi',O,'int')
exec(seg("H='struct Pm","E('00ab6b0c'"))
b='char b[256]; const char* s = fn_00ab556c(p->m_16, b, ",", " \\t"); *p->m_4 = stub_00ab6a40(b); fn_00ab556c(s, b, ",", " \\t"); *p->m_8 = stub_00ab6a40(b); '
for rt in ('s64','void*','u64'):
    E('00ab6b0c','void* a, void* q, Pm* p','PvS_P2Pm',[b+x.replace('-1','(%s)-1'%rt).replace('0;','(%s)0;'%rt) if rt=='void*' else b+x for x in ['if (*p->m_4 == 0 || *p->m_8 == 0) return -1; return 0;','return *p->m_4 == 0 || *p->m_8 == 0 ? -1 : 0;']],rt.replace('s64','long long'))
exec(t[t.index("H='''typedef long long s64; struct Cc"):t.index("E('00ab6f58'")])
O2=[]
for x in O:
    O2+=[x+' return o;', x.replace('(s64)c->m_220 * (int)(r->m_48 / c->m_220 + i)','(s64)c->m_220 * (int)(i + r->m_48 / c->m_220)')+' return o;']
E('00ab6f58','Cc* c, Rg* r, int i, Ot* o','P2CcP2RgiP2Ot',O2,'Ot*')
exec(t[t.index("H='''typedef long long s64; struct Bk"):t.index("O=[]\nfor c1")])
H=H.replace('s64 m_40, m_48; }','s64 m_40[2]; }')+'static inline bool eq(const s64* a, const s64* b) { return a[0] == b[0] && a[1] == b[1]; }\nstatic inline bool ne(const s64* a, const s64* b) { return a[0] != b[0] || a[1] != b[1]; }\n'
O=[]
for l in ('for (int i = 0; i < c->m_224; i++) { Bk* e = &c->m_228[i];','Bk* e = c->m_228; for (int i = 0; i < c->m_224; i++, e++) {'):
  for q in ('if (e->m_0 == 2) continue; if (k->m_8 != e->m_24) continue; const s64* q = e->m_40; if (LK(k->m_0 != 0) ? ne(q, h) : q[0] != 0) continue;','if (e->m_0 == 2) continue; if (k->m_8 != e->m_24) continue; if (LK(k->m_0 != 0)) { if (!eq(e->m_40, h)) continue; } else if (e->m_40[0] != 0) continue;','if (e->m_0 == 2) continue; if (k->m_8 != e->m_24) continue; if (LK(k->m_0 != 0)) { if (__builtin_memcmp(e->m_40, h, 16)) continue; } else if (e->m_40[0] != 0) continue;'):
    O.append('s64 h[2] = {0, 0}; if (k->m_0) _Z10f_00acefb0PyPKc(h, k->m_0); '+l+q+' if (e->m_0 == 3) return -2; e->m_0 = _Z10f_00ade780v(); return i; } return -1;')
E('00ab72c0','Cd* c, Ky* k','P2CdP2Ky',O,'int')
H=t[t.index("H='struct Rq")+3:].split("'\nE(")[0].replace('\\n','\n')+'static inline void un(const int&) {}\ntemplate<class T> static inline void uu(const T&) {}\n'
E('00ab776c','Rm* c, int h, int i, void* s, Rq* r','P2RmiiPvP2Rq',[u+'char* d = c->m_272 + %s; if (LK(r->m_20 >= 4096)) g_0141c5d8_.m_16(d, s, r->m_20); else fn_00bc8580(d, s, r->m_20); r->m_24 = r->m_20; return true;'%m for u in ('un(h); ','(void)&h; ') for m in ('i * c->m_220','c->m_220 * i')],'bool')
