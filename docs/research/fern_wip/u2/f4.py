exec(open(__import__('os').environ['S']+'/u2/f0.py').read())
O=[]
for gd in GD('Gt','g_01533e90_'):
 for n,d in sf('void','00a3dd4c',''):
  for b in ('if (x && g_01533e90_.m_12 != x) F(); g_01533e90_.m_12 = x;','if (x != 0 && !(g_01533e90_.m_12 == x)) F(); g_01533e90_.m_12 = x;'):
   O.append(('struct Gt { int z[3]; void* m_12; }; '+gd+d,b.replace('F(',n+'(')))
go('00a3ddc8','void* x','Pv',O,'void')
O=[('struct Nd { int z; Nd* m_4; int y[2]; int m_16; }; struct Hd { Nd* m_0; }; extern "C" { extern Hd* g_014313c4_[]; }\n',b) for b in ('Nd* h = g_014313c4_[0]->m_0; Nd* n = h; while (n && n->m_16 != k) { n = n->m_4; if (n == h) return 0; } return n;','Nd* h = g_014313c4_[0]->m_0; Nd* n = h; while (n) { if (n->m_16 == k) return n; n = n->m_4; if (n == h) return 0; } return n;','Nd* h = g_014313c4_[0]->m_0; for (Nd* n = h; n; ) { if (n->m_16 == k) return n; n = n->m_4; if (n == h) n = 0; } return 0;','Nd* h = g_014313c4_[0]->m_0; Nd* n = h; do { if (!n || n->m_16 == k) return n; n = n->m_4; } while (n != h); return 0;','Nd* h = g_014313c4_[0]->m_0; Nd* n = h; do { if (n == 0) break; if (n->m_16 == k) return n; n = n->m_4; } while (n != h); return 0;','Nd* h = g_014313c4_[0]->m_0; if (!h) return h; Nd* n = h; if (n->m_16 == k) return h; do { n = n->m_4; if (n == h || !n) return 0; } while (n->m_16 != k); return n;','Nd* h = g_014313c4_[0]->m_0; if (h) { Nd* n = h; do { if (n->m_16 == k) return n; n = n->m_4; } while (n != h && n); return 0; } return h;','Nd* h = g_014313c4_[0]->m_0; if (h && h->m_16 != k) { Nd* n = h->m_4; while (n != h && n) { if (n->m_16 == k) return n; n = n->m_4; } return 0; } return h;')]
go('00a3eed0','int k','i',O,'Nd*')
O=[('struct Gf { int z; %s (*m_4)(void*); }; '%rr+gd+'extern "C" %s fn_00bcdc40(void*); static inline void fr(void* p) { if (g_015346ac_.m_4) g_015346ac_.m_4(p); else fn_00bcdc40(p); }\n'%r2,b) for rr in ('void','int') for r2 in ('void','int') for gd in GD('Gf','g_015346ac_','{1}') for b in ('void* q = *p; if (q) { if (g_015346ac_.m_4) g_015346ac_.m_4(q); else fn_00bcdc40(q); *p = 0; } return 0;','if (*p) { fr(*p); *p = 0; } return 0;','if (*p) { void (*f_)(void*) = (void (*)(void*))g_015346ac_.m_4; if (!f_) f_ = (void (*)(void*))fn_00bcdc40; f_(*p); *p = 0; } return 0;','if (*p) { if (!g_015346ac_.m_4) fn_00bcdc40(*p); else g_015346ac_.m_4(*p); *p = 0; } return 0;')]
go('00a3fc2c','void** p','PPv',O,'int')
for a,fn,sg,m,pre,post,ar in (('00a4f0d0','00a4f028','void* a, void* p, int n, void* e','PvS_iS_','a, ',', e','void*, Bs*, void*'),('00a4ef04','00a4e8ac','void* a, void* b, void* c, void* p, int n, void* e','PvS_S_S_iS_','a, b, c, ',', e','void*, void*, void*, Bs*, void*')):
 O=[]
 for n,d in sf('u32',fn,ar):
  for b in ('Bs s; if (p) { s.m_0 = p; s.m_4 = n; s.m_64 = n; s.m_68 = 1; } else { if (n) return 2; s.m_68 = 0; s.m_64 = 0; } return C;','Bs s; if (!p) { if (n) return 2; s.m_64 = s.m_68 = 0; } else { s.m_0 = p; s.m_4 = n; s.m_64 = n; s.m_68 = 1; } return C;'):
   O.append((BS%14+d,b.replace('C;','%s(%s&s%s);'%(n,pre,post))))
 go(a,sg,m,O,'u32')
O=[]
for gd in ('static const Er g_011bcd5c_[560] = {{1}};\n','extern const Er g_011bcd5c_[560]; const Er g_011bcd5c_[560] = {{1}};\n','Er g_011bcd5c_[560] = {{1}};\n','Er g_011bcd5c_[560];\n'):
 for b in ('if (r >= 0) return 0; for (int i = 0; i < 560; i++) if (g_011bcd5c_[i].a == r) return g_011bcd5c_[i].b; return 100;','if (r >= 0) return 0; const Er* e = g_011bcd5c_; for (int i = 0; i < 560; i++) if (e[i].a == r) return e[i].b; return 100;','if (r >= 0) return 0; const Er* e = g_011bcd5c_; for (int i = 0; i < 560; i++, e++) if (e->a == r) return g_011bcd5c_[i].b; return 100;','if (r < 0) { for (int i = 0; i < 560; i++) { if (g_011bcd5c_[i].a == r) return g_011bcd5c_[i].b; } return 100; } return 0;','if (r >= 0) return 0; int i; for (i = 0; i < 560; i++) if (g_011bcd5c_[i].a == r) break; if (i == 560) return 100; return g_011bcd5c_[i].b;'):
  O.append(('struct Er { int a; u32 b; }; '+gd,b))
go('00a586d4','int r','i',O,'u32')
VT=PR_+'struct Vt { int z[4]; u32 (*m_16)(void*, Pp); }; '
for a,off,gi in (('00a59c58',0,0),('00a59cc8',8,1),('00a59f38',300,1)):
 O=[]
 for pt in ('struct Pp { int a, b; };\n','struct Pp { int a, b; Pp() {} Pp(const Pp& o) : a(o.a), b(o.b) {} };\n','struct Pp { void* a; int b; };\n','union Pp { struct { int a, b; }; u64 v; };\n','struct Pp { int a, b; } __attribute__((packed, aligned(4)));\n','struct Pp { int a[2]; };\n'):
   v='extern "C" { extern Vt g_01354784_; extern void* g_015349d0_[]; }\n'
   for b in ('if (!o) return 0; return G_.m_16(g_015349d0_[%d], o->p);'%gi,'if (!o) return 0; Pp t = o->p; return G_.m_16(g_015349d0_[%d], t);'%gi,'if (!o) return 0; return cl(o->p);','if (!o) return 0; Pp t; t = o->p; return cl(t);','if (!o) return 0; Pp t; t.b = o->p.b; t.a = o->p.a; return G_.m_16(g_015349d0_[%d], t);'%gi,'if (!o) return 0; Pp t; t.a = o->p.a; t.b = o->p.b; return cl(t);','if (!o) return 0; const Pp& r = o->p; return cr(r);'):
    if 'a[2]' in pt and 't.a' in b: continue
    O.append((VT.replace(PR_,pt)+'struct Ob { %s Pp p; }; '%('char z[%d];'%off if off else '')+v+'static inline u32 cl(Pp p) { return g_01354784_.m_16(g_015349d0_[%d], p); } static inline u32 cr(const Pp& p) { return g_01354784_.m_16(g_015349d0_[%d], p); }\n'%(gi,gi),b.replace('G_','g_01354784_')))
 go(a,'Ob* o','P2Ob',O,'u32')
