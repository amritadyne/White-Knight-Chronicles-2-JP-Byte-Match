import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/q1.py').read(); exec(t[:t.index("H=SN\nL=")])
H=ND+NX+'struct Vc : Nd { int m_12; struct Gp* m_16; char z20[34]; signed char m_54; char z55; short m_56[8]; }; struct Gp { char z[12]; int m_12; char z16[8]; Nd m_24; }; struct Cm { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }\n'
V='for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { '
def I(b,v='v'): return ['for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { %s } }'.replace('v->',v+'->')%b.replace('X',v+'->m_56[i]'),'for (int i = 0; i < v->m_54; i++) { short* x = &v->m_56[i]; if (*x >= 0) { %s } }'.replace('v->',v+'->')%b.replace('X','*x')]
Z='fn_00a8e368(X, 2, 0, 0); if (z) { fn_00a88434(X); X = -1; }'
E('00a86b64','Gp* g, Cm* q','P2GpP2Cm',['int sh = q->m_0 == 6 ? 0 : 24; int k = q->m_4; int z = q->m_8; '+V+'if ((v->m_8 >> sh) == k) { '+i+' } }' for i in I(Z)])
E('00a86a58','Gp* g, Cm* q','P2GpP2Cm',['int z = q->m_4; '+V+i+' }' for i in I(Z)])
E('00a861fc','Gp* g, Cm* q','P2GpP2Cm',['int z = q->m_4; int n = z ? g->m_12 | 4 : g->m_12 & ~4; if (g->m_12 != n) { g->m_12 = n; '+V+i+' } }' for i in I('fn_00a8e368(X, 6, z, 0);')])
A=I('if (c || X != a) fn_00a8e368(X, 3, 0, 0); fn_00a88434(X); X = -1;'); B=I('fn_00a8e368(X, 3, 0, 0); fn_00a88434(X); X = -1;','w')
E('00a85fa8','int a, Vc* v, int c','iP2Vci',[x+' Gp* g = v->m_16; for (Vc* w = nxt<Vc>(&g->m_24); w; w = nxt<Vc>(w)) { if (w != v && w->m_8 == v->m_8) { '+y+' } }' for x in A for y in B]+[x+' for (Vc* w = nxt<Vc>(&v->m_16->m_24); w; w = nxt<Vc>(w)) { if (w != v && w->m_8 == v->m_8) { '+y+' } }' for x in A for y in B])
H=ND+NX+'struct Dv : Nd { int m_12; u8 m_16, m_17; }; struct Gd { char z[68]; Nd m_68; }; extern Gd g_01534b84_;\n'+stub('int','stub_00a80090','Dv*, int, int')+stub('void','stub_00a8023c','Dv*')
E('00a803bc','','v',['Dv* n; for (Dv* d = nxt<Dv>(&g_01534b84_.m_68); d; d = n) { n = nxt<Dv>(d); if (d->m_17 && stub_00a80090(d, 2, 1)) stub_00a8023c(d); }','Dv* d = nxt<Dv>(&g_01534b84_.m_68); while (d) { Dv* n = nxt<Dv>(d); if (d->m_17) { if (stub_00a80090(d, 2, 1)) stub_00a8023c(d); } d = n; }'])
