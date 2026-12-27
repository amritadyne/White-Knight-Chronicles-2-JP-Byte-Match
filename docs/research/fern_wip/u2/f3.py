exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
def GD(t,n,ini='{1}'): return ('extern "C" { extern %s %s; }\n'%(t,n),'%s %s = %s;\n'%(t,n,ini))
def go(a,sg,m,O,ret,w=500):
    try: G(a,sg,m,O,ret,w=w)
    except Exception as e: print(a,'ERR',e)
def sf(ret,n,args): return (('fn_'+n,'extern "C" %s fn_%s(%s);\n'%(ret,n,args)),('stub_'+n,stub(ret,'stub_'+n,args)))
go('00a361dc','Ps** o','PP2Ps',[('struct Ps { char z[1032]; int m_1032; int y; int m_1040; char y2[264]; Ps* m_1308; }; struct Gx { char z[4232]; Ps* m_4232; }; extern "C" { extern Gx* g_014313c0_[]; Ps* fn_00a355c8(int); }\n','if (!o) return 3; *o = fn_00a355c8(1312); if (!*o) return 20; (*o)->m_1308 = g_014313c0_[0]->m_4232; g_014313c0_[0]->m_4232 = *o; '+x+' return 0;') for x in ('(*o)->m_1032 = 0; (*o)->m_1040 = 0;','(*o)->m_1040 = (*o)->m_1032 = 0;','Ps* p = *o; p->m_1032 = 0; p->m_1040 = 0;')],'u32')
O=[('struct R6 { int a[6]; }; struct R9 { R6 r; int z[%d]; };\nextern "C" u32 fn_00a38034(R9*, u32);\n'%n,b) for n in (1,2,3,4,5,6) for b in ('if (!o) return 3; R9 t; u32 r = fn_00a38034(&t, x); *o = t.r; return r;','if (!o) return 3; R9 t; u32 r = fn_00a38034(&t, x); o->a[0] = t.r.a[0]; o->a[1] = t.r.a[1]; o->a[2] = t.r.a[2]; o->a[3] = t.r.a[3]; o->a[4] = t.r.a[4]; o->a[5] = t.r.a[5]; return r;')]
O+=[('struct R6 { int a[6]; } __attribute__((aligned(16)));\nstruct R7 { int a[6]; };extern "C" u32 fn_00a38034(R7*, u32);\n','if (!o) return 3; R7 t __attribute__((aligned(16))); u32 r = fn_00a38034(&t, x); *(R7*)o = t; return r;')]
go('00a385dc','R6* o, u32 x','P2R6j',O,'u32')
O=[]
for r in ('u32','int'):
 for t in ('void*','int','u32'):
  for n,d in sf(r,'00a3c3fc','Qq*, void*, void*'):
   for b in ('if (!q) return 2; if (p) goto l; if (q->m_24) return 2; m: return F(q, p, q->m_20); l: if (!q->m_20) return 201; goto m;','if (q == 0 || (p == 0 && q->m_24 != 0)) return 2; if (p != 0 && q->m_20 == 0) return 201; return F(q, p, q->m_20);','if (q && (p || !q->m_24)) { if (!p || q->m_20) return F(q, p, q->m_20); return 201; } return 2;','if (!q) return 2; if (!p && q->m_24) return 2; void* x = q->m_20; if (p && !x) return 201; return F(q, p, x);'):
    O.append(('struct Qq { int z[5]; void* m_20; int m_24; };\n'+d,b.replace('F(',n+'(')))
go('00a3c544','Qq* q, void* p','P2QqPv',O,'u32')
PR_='struct Pp { int a, b; };\n'
for r in ('int','u32'):
 O=[]
 for gd in GD('Gt','g_01533e90_'):
  for ty in ('Pp','u64'):
   for n,d in sf(r,'00a3d614','int, int*, %s, void*'%ty): O.append((ty,(PR_+'struct Gt { int m_0; int m_4; }; '+gd+d,'*o = 0; if (!g_01533e90_.m_0) return 5; return %s(g_01533e90_.m_4, o, v, p);'%n)))
 go('00a3d774','int* o, Pp v, void* p','Pi2PpPv',[x for t,x in O if t=='Pp'],r)
O=[]
for gd in GD('Gt','g_01533e90_'):
 for n,d in sf('void','00a3dd4c','')+sf('void','00a3dd4c','void*'):
  d=d
  c='x' if 'void*' in d else ''
  for b in ('if (x && x != g_01533e90_.m_12) F(C); g_01533e90_.m_12 = x;','if (x) { if (x != g_01533e90_.m_12) F(C); } g_01533e90_.m_12 = x;','if (x) { if (x != g_01533e90_.m_12) F(C); g_01533e90_.m_12 = x; } else g_01533e90_.m_12 = 0;'):
   O.append(('struct Gt { int z[3]; TT m_12; }; '+gd+d,b.replace('F(',n+'(').replace('C',c)))
go('00a3ddc8','void* x','Pv',[(h.replace('TT','void*'),b) for h,b in O],'void')
go('00a3ddc8','int x','i',[(h.replace('TT','int').replace('void*','int'),b) for h,b in O],'void')
O=[('struct Nd { int z; Nd* m_4; int y[2]; int m_16; }; struct Hd { Nd* m_0; }; extern "C" { extern Hd* g_014313c4_[]; }\n',b) for b in ('Nd* h = g_014313c4_[0]->m_0; Nd* n = h; while (n && n->m_16 != k) { n = n->m_4; if (n == h) n = 0; } return n;','Nd* h = g_014313c4_[0]->m_0; Nd* n = h; if (n) { do { if (n->m_16 == k) return n; n = n->m_4; } while (n != h && n); return 0; } return h;','Nd* n = g_014313c4_[0]->m_0; Nd* h = n; while (n) { if (n->m_16 == k) return n; n = n->m_4; if (n == h) return 0; } return n;','Nd* h = g_014313c4_[0]->m_0; Nd* n = h; while (n) { if (n->m_16 == k) return n; n = n->m_4; if (n == h) break; } return 0;','Nd* h = g_014313c4_[0]->m_0; if (!h || h->m_16 == k) return h; for (Nd* n = h->m_4; n != h && n; n = n->m_4) if (n->m_16 == k) return n; return 0;','Nd* h = g_014313c4_[0]->m_0; Nd* n = h; while (n != 0 && n->m_16 != k) { n = n->m_4; if (h == n) return 0; } return n;')]
go('00a3eed0','int k','i',O,'Nd*')
O=[('struct Gf { int z; void (*m_4)(void*); }; '+gd+'extern "C" void fn_00bcdc40(void*);\n',b) for gd in GD('Gf','g_015346ac_','{1}') for b in ('if (*p) { if (g_015346ac_.m_4) g_015346ac_.m_4(*p); else fn_00bcdc40(*p); *p = 0; } return 0;',)]
go('00a3fc2c','void** p','PPv',O,'int')
O=[('struct Gm { char z[9]; u8 m_9; char y[2]; char m_12[4]; }; '+gd+d1+d2,'u32 r = 1600; if (g_01534708_.m_9 != 1) { %s(); r = %s(g_01534708_.m_12); if (r == 0) g_01534708_.m_9 = 1; } return r;'%(n1,n2)) for gd in GD('Gm','g_01534708_') for n1,d1 in sf('void','00a4434c','') for n2,d2 in sf('u32','00a43dd4','char*')]
go('00a440d0','','v',O,'u32')
BS='struct Bs { void* m_0; int m_4; int z[%d]; int m_64, m_68; };\n'
for a,fn,sg,m,pre,post,ar in (('00a4f0d0','00a4f028','void* a, void* p, int n, void* e','PvS_iS_','a, ',', e','void*, Bs*, void*'),('00a4ef04','00a4e8ac','void* a, void* b, void* c, void* p, int n, void* e','PvS_S_S_iS_','a, b, c, ',', e','void*, void*, void*, Bs*, void*')):
 O=[]
 for n,d in sf('u32',fn,ar):
  for b in ('Bs s; if (p) { s.m_0 = p; s.m_4 = n; s.m_64 = n; s.m_68 = 1; } else { if (n) return 2; s.m_64 = 0; s.m_68 = 0; } return C;','Bs s; if (!p) { if (n) return 2; s.m_64 = n; s.m_68 = 0; } else { s.m_0 = p; s.m_4 = n; s.m_64 = n; s.m_68 = 1; } return C;','if (!p && n) return 2; Bs s; if (p) { s.m_0 = p; s.m_64 = n; s.m_68 = 1; s.m_4 = n; } else { s.m_64 = 0; s.m_68 = 0; } return C;','Bs s; if (!p) { if (n) return 2; s.m_64 = 0; s.m_68 = 0; } else { s.m_64 = n; s.m_68 = 1; s.m_0 = p; s.m_4 = n; } return C;'):
   O.append((BS%14+d,b.replace('C;','%s(%s&s%s);'%(n,pre,post))))
 go(a,sg,m,O,'u32')
O=[]
for r in ('int','u32'):
 for n,d in sf(r,'00a5265c','void*'):
  for b in ('T* t = s->m_120; if (t) { if (F(t) != 1) t = 0; return t; } return 0;','T* r = 0; if (s->m_120) { r = s->m_120; if (F(r) != 1) r = 0; } return r;','if (s->m_120) return F(s->m_120) == 1 ? s->m_120 : 0; return 0;','T* t = s->m_120; if (!t) return 0; return F(t) == 1 ? t : 0;'):
   O.append(('struct T; struct Sy { char z[120]; T* m_120; };\n'+d,b.replace('F(',n+'(')))
go('00a526ac','Sy* s','P2Sy',O,'T*')
go('00a58520','Sz* s','P2Sz',[('struct Sz { int m_0; u32 m_4; };\n',b) for b in ('s->m_4++; if (s->m_4 == 0) s->m_4 = 1; return s->m_4;','if (++s->m_4 == 0) s->m_4 = 1; return s->m_4;')],'u32')
O=[('struct Er { int a; u32 b; }; '+gd,b) for gd in ('extern "C" { extern const Er g_011bcd5c_[]; }\n','extern const Er g_011bcd5c_[560]; const Er g_011bcd5c_[560] = {{1}};\n') for b in ('if (r >= 0) return 0; for (int i = 0; i < 560; i++) if (g_011bcd5c_[i].a == r) return g_011bcd5c_[i].b; return 100;','if (r < 0) { for (u32 i = 0; i < 560; i++) { if (g_011bcd5c_[i].a == r) return g_011bcd5c_[i].b; } return 100; } return 0;')]
go('00a586d4','int r','i',O,'u32')
PV='struct Pv { void* p; int n; };\n'
O=[(PV+'struct Gi { void* m_0; void* m_4; }; '+gd+'extern "C" { extern void* g_01365ccc_[]; }\n',b) for gd in GD('Gi','g_015349c8_','{(void*)1}') for b in ('if (!g_015349c8_.m_4) return -1; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; o->p = g_015349c8_.m_4; o->n = 0; return 0;','int r = -1; void* q = g_015349c8_.m_4; if (q) { if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; o->p = q; o->n = 0; r = 0; } return r;','void* q = g_015349c8_.m_4; if (!q) return -1; if (!g_015349c8_.m_0) g_015349c8_.m_0 = g_01365ccc_; o->n = 0; o->p = q; return 0;')]
go('00a589a4','Pv* o','P2Pv',O,'int')
VT=PR_+'struct Vt { int z[4]; u32 (*m_16)(void*, Pp); }; '
for a,off,gi in (('00a59c58',0,0),('00a59cc8',8,1),('00a59f38',300,1)):
 O=[]
 for v in ('extern "C" { extern Vt g_01354784_; }\n','extern "C" { extern const Vt g_01354784_; }\n','extern "C" { extern Vt g_01354784_[]; }\n'):
  for q in ('extern "C" { extern void* g_015349d0_[]; }\n','void* g_015349d0_[2] = {(void*)1};\n'):
   for b in ('if (!o) return 0; return G_.m_16(g_015349d0_[%d], o->p);'%gi,'u32 r = 0; if (o) r = G_.m_16(g_015349d0_[%d], o->p); return r;'%gi):
    O.append((VT+'struct Ob { %s Pp p; }; '%('char z[%d];'%off if off else '')+v+q,b.replace('G_','g_01354784_[0]' if '[]' in v else 'g_01354784_')))
 go(a,'Ob* o','P2Ob',O,'u32')
O=[(VT+v+q,'return g_01354784_.m_16(g_015349d0_[1], p);') for v in ('extern "C" { extern Vt g_01354784_; }\n','extern "C" { extern const Vt g_01354784_; }\n') for q in ('extern "C" { extern void* g_015349d0_[]; }\n','void* g_015349d0_[2] = {(void*)1};\n')]
go('00a5af24','Pp p','2Pp',O,'u32')
