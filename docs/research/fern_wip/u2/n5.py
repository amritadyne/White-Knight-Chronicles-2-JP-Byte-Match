import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/n3.py').read(); T0=t; exec(t[:t.index("H='struct Wv")]); t=T0
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
i=t.index("struct Tb {"); j=t.index("'+stub('Rs*'")
H=LE+t[i:j].replace('\\n','\n').replace("struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[4]; E5 v[1]; };","struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[2]; E5 v[1]; };")+'struct E8 { u32 m_0, m_4; }; struct TE { u32 a[2]; E8 v[1]; }; struct S1 { u32 a, m_4; u32 m_8[1]; };\n'+stub('Rs*','stub_00a93b0c','int, const char*')
H=H.replace('T2* m_60','struct TE* m_60')
H0=H; H+='extern u8 g_012043a0_[];\n'
for a,n,m,c in (('00a96f20','FindConf','m_104','m_108'),('00a96fd8','FindBusParam','m_96','m_100')):
    E(a,'int id, int k','ii',[('Rs* r = stub_00a93b0c(id, "%s"); if (!r) return 0; if (!r->M || k < 0 || k > r->C - 1) return 0; E5* e = &r->M->v[k]; '%n).replace('r->M','r->'+m).replace('r->C','r->'+c)+q for q in ('u32 v = e->m_8; u32 b = (u32)r->m_20; u32 o = le(v); if (v == 0) return ""; return (char*)(o + b);',)],'const char*')
H=H0
B='if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { if (o) *o = r->m_20 + le(e->m_4); c++; o++; } '
E('00a949cc','int id, char** o, int bit, const char* n','iPPciPKc',['Rs* r = stub_00a93b0c(id, n); if (!r) return 0; if (!r->m_60) return 0; int c = 0; E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++) { '+B+'} return c;','Rs* r = stub_00a93b0c(id, n); if (!r) return 0; E8* e; if (!r->m_60) return 0; int n1 = r->m_64; int c = 0; e = r->m_60->v; for (int i = 0; i < n1; i++, e++) { '+B+'} return c;','Rs* r = stub_00a93b0c(id, n); if (!r) return 0; if (!r->m_60) return 0; int c = 0; int i = 0; for (E8* e = r->m_60->v; i < r->m_64; i++, e++) { '+B+'} return c;'],'int')
PRE='Rs* r = stub_00a93b0c(id, "IsSeqLoop"); '
b1='S1* s = (S1*)(r->m_20 + o); if (j > (int)le(s->m_4) - 1) return 0; int q = le(s->m_8[j]); if (q == 0) return 0; return *(u8*)(r->m_20 + q) & 1;'
E('00a94444','int id, int k, int j','iii',[PRE+'if (!r) return 0; if (!r->m_52) return 0; if (k < 0) return 0; if (k > r->m_56 - 1) return 0; int o = le(r->m_52->v[k]); if (o == 0) return 0; char* b = r->m_20; if (j < 0) return 0; '+b1,PRE+'char* z = 0; if (r && r->m_52 && k >= 0 && k <= r->m_56 - 1) { int o = le(r->m_52->v[k]); if (o != 0 && j >= 0) { S1* s = (S1*)(r->m_20 + o); if (j <= (int)le(s->m_4) - 1) { int q = le(s->m_8[j]); if (q != 0) return *(u8*)(r->m_20 + q) & 1; } } } return 0;'],'int')
H=H0+'struct Sm { signed char m_0, m_1; short m_2; short m_4, m_6; }; struct So { int m_0, m_4, m_8; float m_12; int m_16; };\nstatic inline short lh(unsigned short x) { return (x << 8) | (x >> 8); }\n'
E('00a9415c','int id, int k, int j, So* o','iiiP2So',['Rs* r = stub_00a93b0c(id, "GetWaveSurroundInfo"); if (!r) return 0; if (!r->m_44 || k < 0 || k > r->m_48 - 1) return 0; E8* e = &((TE*)r->m_44)->v[k]; if (j < 0 || j > (int)le(e->m_0) - 1) return 0; Sm* s = (Sm*)(r->m_20 + le(e->m_4)) + j; if (o) { o->m_0 = s->m_0; o->m_4 = s->m_1; o->m_8 = lh(s->m_2); o->m_12 = lh(s->m_4) * (1.0f / 4096); o->m_16 = lh(s->m_6) >> 5; } return 1;','Rs* r = stub_00a93b0c(id, "GetWaveSurroundInfo"); if (!r) return 0; if (!r->m_44 || k < 0 || k > r->m_48 - 1) return 0; if (j < 0 || j > (int)le(r->m_44->v[k][0]) - 1) return 0; Sm* s = (Sm*)(r->m_20 + le(r->m_44->v[k][1])) + j; if (o) { o->m_0 = s->m_0; o->m_4 = s->m_1; o->m_8 = lh(s->m_2); o->m_12 = lh(s->m_4) / 4096.0f; o->m_16 = lh(s->m_6) >> 5; } return 1;'],'int')
H=LE+'struct Ix { u32 m_0; int m_4, m_8; u32* m_12; void* m_16; }; extern "C" int fn_00bc97a0(const char*, const char*);\n'
def Ixb(z): return 'if (x->m_0 == 0) return 0; int lo = 0; int hi = x->m_8 - 1; while (lo <= hi) { int m = lo + (hi - lo) / 2; '+z+' if (c > 0) hi = m - 1; else if (c < 0) lo = m + 1; else { *o = m; return x->m_16; } } if (x->m_4 >= 0 && *d < 0) *d = x->m_4; return 0;'
Z=['u32 v = x->m_12[m]; const char* s = v ? (const char*)(le(v) + x->m_0) : ""; int c = fn_00bc97a0(s, n);','u32 v = x->m_12[m]; u32 q = le(v); const char* s; if (v == 0) s = ""; else s = (const char*)(q + x->m_0); int c = fn_00bc97a0(s, n);']
E('00a93978','Ix* x, const char* n, int* o, int* d','P2IxPKcPiS3_',[Ixb(z).replace('(hi - lo) / 2',q) for z in Z for q in ('(hi - lo) / 2','((hi - lo) >> 1)')],'void*')
