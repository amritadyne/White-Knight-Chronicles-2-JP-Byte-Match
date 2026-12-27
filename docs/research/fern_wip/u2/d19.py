exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
L='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
R='struct Cr { u32 m_0, m_4, m_8, m_12, m_16, m_20, m_24, m_28; }; struct Ct { char z[20]; char* m_20; char y[88]; char* m_112; int m_116; }; struct Ho { char* m_0; int m_4, m_8; char *m_12, *m_16; };\n'
for pu in (' __attribute__((pure))',''):
 for rp in ('static inline char* rp(u32 o, char* b) { return o ? b + le(o) : 0; }\n','static inline char* rp(u32 o, char* b) { if (o) return b + le(o); return 0; }\n'):
  for sp in ('e->m_4 ? c->m_20 + le(e->m_4) : ""','rs(e->m_4, c->m_20)'):
   h=L+rp+R+'static inline const char* rs(u32 o, char* b) { return o ? b + le(o) : ""; }\nextern "C" { void fn_00a96130(Ho*); int fn_00bc97a0(const char*, const char*)%s; }\n'%pu
   bodyA='o->m_0 = c->m_20; o->m_4 = le(e->m_12); o->m_8 = le(e->m_20); o->m_12 = rp(e->m_24, c->m_20); o->m_16 = rp(e->m_28, c->m_20); k++;'
   for q in ('if ((int)le(e->m_8) == j) { if (fn_00bc97a0(SP, n) == 0) { switch (le(e->m_8)) { case 0: BA break; } } }','int t = le(e->m_8); if (t == j) { const char* s = SP; if (fn_00bc97a0(s, n) == 0) { if (t == 0) { BA } } }','int t = le(e->m_8); if (t == j) { const char* s = SP; if (fn_00bc97a0(s, n) == 0) { switch (j) { case 0: BA break; } } }','int t = le(e->m_8); if (t != j) continue; if (fn_00bc97a0(SP, n)) continue; if (t) continue; BA','int t = le(e->m_8); if (t != j) continue; if (fn_00bc97a0(SP, n)) continue; switch (t) { case 0: BA break; default: break; }'):
    for lp in ('for (int j = 0; j < 1; j++) for (int i = 0; i < c->m_116; i++) { E Q }','for (int j = 0; j <= 0; j++) { for (int i = 0; i < c->m_116; i++) { E Q } }','int j = 0; do { for (int i = 0; i < c->m_116; i++) { E Q } } while (++j < 1);','int j = 0; while (j < 1) { int i = 0; while (i < c->m_116) { E i++; Q } j++; }','int m = c->m_116; for (int j = 0; j < 1; j++) for (int i = 0; i < m; i++) { E Q m = c->m_116; }'):
     for E in ('Cr* e = &r[i];','Cr* e = &((Cr*)(c->m_112 + 8))[i];'):
      if 'c->m_112' in E and pu=='' : continue
      b='fn_00a96130(o); int k = 0; if (c->m_112) { Cr* r = (Cr*)(c->m_112 + 8); '+lp.replace('E',E).replace('Q',q).replace('BA',bodyA).replace('SP',sp)+' } return k;'
      O.append((h,b))
print(len(O))
G('00a9614c','Ho* o, Ct* c, const char* n','P2HoP2CtPKc',O,'int',w=1900)
