import itertools
src=open(__import__('os').environ['S']+'/u2/ra1.py').read(); exec(src[:src.index("A='(const int*)f3")])
W=['fd','fe','ff','fg','fi','fk']
V=[]
AD=['f3(t, t->m_64, t->m_16)','f4(t, t->m_16, t->m_64)','((char*)t->m_64 + (u32)t + t->m_16)','f3((void*)t->m_64, (u32)t, t->m_16)']
for a in AD:
 for w in W:
  for body in ('{ int n = t->m_50; *o = %s(p, n, *ids); ids++; o++; }','{ int n = t->m_50; o[i] = %s(p, n, ids[i]); }','{ int id = ids[i]; int n = t->m_50; o[i] = %s(p, n, id); }','{ o[i] = %s(p, t->m_50, ids[i]); }'):
   for lp in ('for (u32 i = 0; i < c; i++) ','for (u32 i = 0; i != c; i++) '):
    for pre in ('if (c) { const int* p = (const int*)A; L }','const int* p = (const int*)A; L'):
     V.append(h+'void f(const Tm* t, const int* ids, u16* o, u32 c) { '+pre.replace('L',lp+body%w).replace('A',a)+' }\n// as ._Z1fPK2TmPKiPtj 00b60d44\n')
go('00b60d44',V)
src=open(S+'/u2/ra1.py').read(); exec(src[src.index("h2='''"):src.index("V=[]\nFB=")])
i=h.index('static inline u16 fd'); fns=h[i:].replace('Tm*','Hd*').replace('m_50','m_16')
fns+='static inline u16 fm(const int* p, u32 n, int id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n; }\nstatic inline int fn(const int* p, u16 n, int id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return (u16)i; return n; }\nstatic inline u16 fo(const int* p, u16 n, int id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n; }\nstatic inline u16 fp(const int* p, u32 n, int id) { u32 i = 0; for (; i != n; i++) if (p[i] == id) return i; return n; }\nstatic inline u16 fq(const int* p, u32 n, int id) { u32 i = 0; for (; i < n; i++) if (p[i] == id) break; return i; }\nstatic inline u32 fr(const int* p, u32 n, int id) { for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n; }\n'
V=[]
for w in W+['fm','fn','fo','fp','fq','fr']:
 for ps in ('f3(t, l->m_16, t->m_16)','f3((void*)l->m_16, (u32)t, t->m_16)','f5(l->m_16, t, t->m_16)'):
  for nt in ('int','u16','u32'):
   for rt in ('int','u16'):
    for ls in ('Ls* l = t->m_52 ? (Ls*)f3(t, t->m_52, t->m_16) : 0; if (!l) return 0; ','if (!t->m_52) return 0; Ls* l = (Ls*)f3(t, t->m_52, t->m_16); if (!l) return 0; '):
     for idt in ('int id = fn_00b63da8(s); ','u32 h = fn_00b63da8(s); '):
      ff='id' if idt[0]=='i' else 'h'
      V.append(h2+fns+'int f(const Hd* t, const char* s) { '+idt+ls+'%s n = l->m_10; %s r = %s((const int*)%s, n, %s); return %sr; }\n// as ._Z1fPK2HdPKc 00b63c9c\n'%(nt,rt,w,ps,ff,'(u16)'))
go('00b63c9c',V)
