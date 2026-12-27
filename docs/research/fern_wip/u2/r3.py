import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/r1.py').read(); T1r=t; exec(t[:t.index("H=base\n")]); t=T1r
N2='static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }\n'
base=base.replace(NX,N2+NX)
LG='if (g_0141b690_[0] & 2) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 400, "empty memory stream slot (%X, %d, %d)\\n", p, a, b); return -1;'
b0=base
for ext in ('','extern '):
  base=b0.replace('Gd g_01534b84_;',ext+'Gd g_01534b84_;')
  V2('00a80b10','void* p, int a, int b','Pvii',[x%y for x in ('Bs* s = (Bs*)nx(&g_01534b84_.m_44); if (!s) { '+LG.replace('%','%%')+' } s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; %s unl(s); ins(s, &g_01534b84_.m_28); return s->m_8;','Nd* n = nx(&g_01534b84_.m_44); if (!n) { '+LG.replace('%','%%')+' } Bs* s = (Bs*)n; s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; %s unl(n); ins(n, &g_01534b84_.m_28); return s->m_8;','Nd* n = g_01534b84_.m_44.m_4; if (n->m_8 < 0) { '+LG.replace('%','%%')+' } Bs* s = (Bs*)n; s->m_16 = (u32)p; s->m_20 = a; s->m_24 = b; %s unl(n); ins(n, &g_01534b84_.m_28); return n->m_8;') for y in ('s->m_32 = 0; s->m_28 = 0;','s->m_28 = 0; s->m_32 = 0;')],'int')
H=ND+N2+'struct Tk : Nd { int z; }; struct Gg { char z[24]; Nd m_24; };\n'+stub('void','stub_00a83f98','Tk*')
E('00a840bc','Gg* g, int k, int h','P2Ggii',['Tk* n; for (Tk* t = (Tk*)nx(&g->m_24); t; t = n) { n = (Tk*)nx(t); if ((t->m_8 >> h) == k) stub_00a83f98(t); }','Tk* n; for (Tk* t = (Tk*)nx(&g->m_24); t; t = n) { n = (Tk*)nx(t); if ((t->m_8 >> h) != k) continue; stub_00a83f98(t); }'])
exec(t[t.index("H='typedef long long s64;\\n'+ND+NX+'struct Vc"):t.index("for a,x in (('00a862f8'")])
H=H.replace('char z[16]; char* m_16;','char z[16]; struct Tz* m_16;').replace('struct Vg {','struct Tz { char z[320]; short m_320[64]; }; struct Vg {')
E('00a85e98','Vg* s, Cm* q','P2VgP2Cm',['Cm c; int i = q->m_4 >> 24; c.m_0 = 0; c.m_4 = q->m_4; c.m_8 = s->m_16->m_320[s->m_56[i][0]]; c.m_12 = s->m_56[i][1]; c.z[0] = q->m_8; c.z[1] = q->m_12; stub_00a859ac(s, &c);','Cm c; Cm* d = &c; int i = q->m_4 >> 24; d->m_0 = 0; d->m_4 = q->m_4; d->m_8 = s->m_16->m_320[s->m_56[i][0]]; d->m_12 = s->m_56[i][1]; d->z[0] = q->m_8; d->z[1] = q->m_12; stub_00a859ac(s, d);'])
