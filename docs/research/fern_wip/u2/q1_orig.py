import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/p1.py').read(); T1=t; exec(t[:t.index("H=SN\ndef G(")]); t=T1
SN0=SN
ND='struct Nd { Nd* m_0; Nd* m_4; int m_8; };\n'
NX='template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }\n'
SN=ND+SN0.replace('struct Sn { char z0[4]; Sn* m_4; int m_8; int m_12;','struct Sn : Nd { int m_12;').replace('struct Gs { int z0[2]; Sn* m_8; char z12[24];','struct Gs { int z0; Nd m_4; char z12[20];')+NX
H=SN
L='for (Sn* s = nxt<Sn>(&g_01538b14_.m_4); s; s = nxt<Sn>(s)) { '
E('00a9c1c4','Sn** o','PP2Sn',['int n = 0; '+L+'o[n] = s; n++; } return n;'],'int')
c0='if (s->m_289 & 2) continue; if (!all && s->m_385 > 0) continue; '
c1='if (!(s->m_289 & 2) && (all || s->m_385 <= 0)) '
E('00a9c218','Sn** o, int all','PP2Sni',['int n = 0; '+L+c0+'o[n] = s; n++; } return n;','int n = 0; '+L+c1+'{ o[n] = s; n++; } } return n;','int n = 0; '+L+c1+'o[n++] = s; } return n;'],'int')
for a,m in (('00a9c294','m_18'),('00a9c320','m_32')):
    E(a,'Sn** o, int k, int all','PP2Snii',['int n = 0; '+L+c0+'if (s->%s == k) { o[n] = s; n++; } } return n;'%m,'int n = 0; '+L+c1+'if (s->%s == k) { o[n] = s; n++; } } return n;'%m],'int')
E('00aa0e34','int* p','Pi',['int n = 0; fn_00a92520(); '+L+'if (fn_00a9c84c(s->m_8, 0)) { if (p) p[n] = s->m_8; n++; } } fn_00a91634(); return n;','int n = 0; fn_00a92520(); '+L+'if (!fn_00a9c84c(s->m_8, 0)) continue; if (p) p[n] = s->m_8; n++; } fn_00a91634(); return n;'],'int')
H=SN+'extern "C" { int fn_00aa4a60(const char*); int fn_00aa4884(const char*, const char*); int fn_00aa4904(const char*, const char*); }\n'
E('00a9fa18','Sn** o, const char* p, int all','PP2SnPKci',['int (*q)(const char*, const char*) = fn_00aa4a60(p) ? fn_00aa4904 : fn_00aa4884; int n = 0; '+L+x+'} return n;' for x in (c0+'if (s->m_300 && q(p, s->m_300)) { o[n] = s; n++; } ',c1+'if (s->m_300 && q(p, s->m_300)) { o[n] = s; n++; } ')],'int')
H=ND+NX+'struct Iv { char z[16]; Iv* m_16; short m_18_; }; struct Rx { char z[18]; short m_18; }; struct Tk : Nd { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx { Rx* z; }; struct Rh { char z[16]; Rx* m_16; }; struct Sq : Nd { int m_12; Rx* m_16; Nd m_20; }; struct Gq { int a; Nd m_4; }; extern Gq g_01538acc_; struct Cm { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm*);\n'+stub('void','stub_00a97ef0','Tk*')
T='for (Tk* t = nxt<Tk>(&s->m_20); t; t = nxt<Tk>(t)) { '
E('00a98834','Sq* s, Cm* q','P2SqP2Cm',['int v = q->m_4; '+T+'Cm c; c.m_0 = 8; c.m_4 = v; fn_00a843c4(t->m_26, &c); t->m_85 = 1; }',T+'Cm c; c.m_0 = 8; c.m_4 = q->m_4; fn_00a843c4(t->m_26, &c); t->m_85 = 1; }'])
E('00a988d8','Sq* s, Cm* q','P2SqP2Cm',['int k = q->m_4; int v = q->m_8; '+T+'if (t->m_8 == k) { Cm c; c.m_0 = 8; c.m_4 = v; fn_00a843c4(t->m_26, &c); t->m_85 = 1; } }'])
E('00a9ba30','Sq* s, Cm* q','P2SqP2Cm',['int v = q->m_4; int n = v ? s->m_12 | 4 : s->m_12 & ~4; if (s->m_12 != n) { s->m_12 = n; '+T+'Cm c; c.m_0 = 21; c.m_4 = v; fn_00a843c4(t->m_26, &c); } }','int v = q->m_4; int n; if (v) n = s->m_12 | 4; else n = s->m_12 & ~4; if (s->m_12 != n) { s->m_12 = n; '+T+'Cm c; c.m_0 = 21; c.m_4 = v; fn_00a843c4(t->m_26, &c); } }'])
E('00a986a4','Rh* p, Cm* q','P2RhP2Cm',['int k = ((Rh*)p->m_16)->m_16->m_18; for (Sq* s = nxt<Sq>(&g_01538acc_.m_4); s; s = nxt<Sq>(s)) { if (s->m_16->m_18 == k) { '+T+'fn_00a843c4(t->m_26, q); } } }'])
E('00a980c4','Sq* s','P2Sq',['Tk* n; for (Tk* t = nxt<Tk>(&s->m_20); t; t = n) { n = nxt<Tk>(t); stub_00a97ef0(t); }','Tk* t = nxt<Tk>(&s->m_20); while (t) { Tk* n = nxt<Tk>(t); stub_00a97ef0(t); t = n; }'])
H=ND+NX+'struct Vc : Nd { int m_12; struct Gp* m_16; char z20[34]; signed char m_54; short m_56[8]; }; struct Gp { char z[24]; Nd m_24; }; struct Cm { int m_0, m_4, m_8; }; extern "C" { void fn_00a8e368(int, int, int, int); void fn_00a88434(int); }\n'
E('00a86b64','Gp* g, Cm* q','P2GpP2Cm',['int sh = q->m_0 != 6 ? 24 : 0; int k = q->m_4; int z = q->m_8; for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { if ((v->m_8 >> sh) == k) { for (int i = 0; i < v->m_54; i++) { if (v->m_56[i] >= 0) { fn_00a8e368(v->m_56[i], 2, 0, 0); if (z) { fn_00a88434(v->m_56[i]); v->m_56[i] = -1; } } } } }','int sh = q->m_0 != 6 ? 24 : 0; int k = q->m_4; int z = q->m_8; for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { if ((v->m_8 >> sh) != k) continue; for (int i = 0; i < v->m_54; i++) { short* x = &v->m_56[i]; if (*x < 0) continue; fn_00a8e368(*x, 2, 0, 0); if (z) { fn_00a88434(*x); *x = -1; } } }'])
