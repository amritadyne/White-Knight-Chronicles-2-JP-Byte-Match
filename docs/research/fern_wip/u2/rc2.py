s=open(__import__('os').environ['S']+'/u2/rc1.py').read(); exec(s[:s.index("go('00ae35f0',V)")].split("h='''")[0]); 
i=s.index("h='''#include \"wkc2.h\"\nstruct Al"); j=s.index("V=[]\nCL="); exec(s[i:j]); k=s.index("MD=["); l=s.index("for a in CL:"); exec(s[k:l])
V=[]
CL=[]
IN=['static inline void cl(Rg* r) { Hd* q = r->m_28; if (q) { int s = r->m_0; q->st(s, (r->m_16 - r->m_24 - 16) >> 4, s != 3, 0); } }\n','static inline void cl(Rg* r) { if (r->m_28) { r->m_28->st(r->m_0, (r->m_16 - r->m_24 - 16) >> 4, r->m_0 != 3, 0); } }\n','static inline void cl(Rg* r) { if (r->m_28) { int s = r->m_0; u32 n = (r->m_16 - r->m_24 - 16) >> 4; Hd* q = r->m_28; q->m_4 = n; q->m_12 = 0; q->m_8 = s != 3; q->m_0 = s; } }\n']
SS=['void st(int a, u32 b, int c, u32 d) { m_0 = a; m_4 = b; m_8 = c; m_12 = d; }','void st(int a, u32 b, int c, u32 d) { m_4 = b; m_12 = d; m_8 = c; m_0 = a; }','void st(int a, u32 b, bool c, u32 d) { m_0 = a; m_4 = b; m_8 = c; m_12 = d; }']
EN+=['Hd* p = (Hd*)(r->m_4 + (r->m_24 = r->m_16)); r->m_0 = 3; r->m_28 = p; p->st(3, 0, 0, p->m_12); r->m_16 += 16; if (r->m_28) r->m_28->m_12 = 1; ','r->m_24 = r->m_16; r->m_28 = (Hd*)(r->m_24 + r->m_4); r->m_0 = 3; Hd* p = r->m_28; p->m_0 = 3; p->m_8 = 0; p->m_4 = 0; r->m_16 += 16; if (r->m_28) p->m_12 = 1; ']
MD+=['if (r->m_20 - r->m_16 < 128) { if (r->m_4 != 0) { if (r->m_28) { r->m_28->m_12 = 1; } fn_00b33864(&r->m_32, 0); } u32 v = fn_00b34268(&r->m_32, &r->m_12, &r->m_8); u32 n = r->m_12; r->m_4 = v; r->m_20 = n; r->m_28 = 0; r->m_16 = 0; r->m_24 = 0; } ']
for ss in SS:
 hh=h.replace('u32 m_12; };\nstruct Rg','u32 m_12; '+ss+' };\nstruct Rg')
 for a in IN:
  for b in MD:
   for c in EN:
     V.append(hh+a+'void f(Tt* t) { Rg* r = t->m_108; cl(r); '+b+c+'fn_00b33864(&r->m_32, 1); fn_0105ab88(g_01550424 + 16); }\n// as ._Z1fP2Tt 00b07e74\n')
go('00b07e74',V)
