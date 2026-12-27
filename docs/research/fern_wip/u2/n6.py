import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/n3.py').read(); T0=t; exec(t[:t.index("H='struct Wv")]); t=T0
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
i=t.index("struct Tb {"); j=t.index("'+stub('Rs*'")
H=LE+t[i:j].replace('\\n','\n').replace("struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[4]; E5 v[1]; };","struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[2]; E5 v[1]; };")+'struct E8 { u32 m_0, m_4; }; struct TE { u32 a[2]; E8 v[1]; }; struct S1 { u32 a, m_4; u32 m_8[1]; };\n'+stub('Rs*','stub_00a93b0c','int, const char*')
H=H.replace('T2* m_60','struct TE* m_60')
H0=H; H+='extern u8 g_012043a0_[];\n'
H=H0
B='if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { if (o) o[c] = r->m_20 + le(e->m_4); c++; } '
E('00a949cc','int id, char** o, int bit, const char* n','iPPciPKc',['Rs* r = stub_00a93b0c(id, n); if (!r) return 0; if (!r->m_60) return 0; int c = 0; E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++) { '+B+'} return c;','Rs* r = stub_00a93b0c(id, n); if (!r) return 0; E8* e; if (!r->m_60) return 0; int n1 = r->m_64; int c = 0; e = r->m_60->v; for (int i = 0; i < n1; i++, e++) { '+B+'} return c;','Rs* r = stub_00a93b0c(id, n); if (!r) return 0; if (!r->m_60) return 0; int c = 0; int i = 0; for (E8* e = r->m_60->v; i < r->m_64; i++, e++) { '+B+'} return c;'],'int')
H=H0+'struct Sm { signed char m_0, m_1; short m_2; short m_4, m_6; }; struct So { int m_0, m_4, m_8; float m_12; int m_16; };\nstatic inline short lh(unsigned short x) { return (x << 8) | (x >> 8); }\n'
O=[]
for K in ('* (1.0f / 4096)','/ 4096.0f'):
  for q in ('E8* e = &((TE*)r->m_44)->v[k]; if (j >= 0 && j <= (int)le(e->m_0) - 1) { u32 b = le(e->m_4); z = 1; if (o) { Sm* s = (Sm*)(r->m_20 + b) + j; BODY } }','E8* e = &((TE*)r->m_44)->v[k]; if (j >= 0 && j <= (int)le(e->m_0) - 1) { Sm* s = (Sm*)(r->m_20 + le(e->m_4)) + j; if (o) { BODY } z = 1; }','if (j >= 0 && j <= (int)le(r->m_44->v[k][0]) - 1) { Sm* s = (Sm*)(r->m_20 + le(r->m_44->v[k][1])) + j; if (o) { BODY } z = 1; }','if (j >= 0 && j <= (int)le(r->m_44->v[k][0]) - 1) { Sm* s = (Sm*)(r->m_20 + le(r->m_44->v[k][1])) + j; z = 1; if (o) { BODY } }'):
    for bd in ('o->m_0 = s->m_0; o->m_4 = s->m_1; o->m_8 = lh(s->m_2); o->m_12 = lh(s->m_4) KK; o->m_16 = lh(s->m_6) >> 5;',):
        O.append('Rs* r = stub_00a93b0c(id, "GetWaveSurroundInfo"); int z = 0; if (r && r->m_44 && k >= 0 && k <= r->m_48 - 1) { '+q.replace('BODY',bd).replace('KK',K)+' } return z;')
E('00a9415c','int id, int k, int j, So* o','iiiP2So',O,'int')
H=LE+'struct Ix { u32 m_0; int m_4, m_8; u32* m_12; void* m_16; }; extern "C" int fn_00bc97a0(const char*, const char*);\n'
O=[]
for z in ('u32 v = a[m]; u32 q = le(v); const char* s; if (v == 0) s = ""; else s = (const char*)(q + b); int c = fn_00bc97a0(s, n);','const char* s = at(b, a[m]); int c = fn_00bc97a0(s, n);'):
  for br in ('if (c > 0) hi = m - 1; else if (c < 0) lo = m + 1; else { *o = m; return x->m_16; }','if (c <= 0) { lo = m + 1; if (c >= 0) { *o = m; return x->m_16; } } else hi = m - 1;'):
    for dc in ('u32 b = x->m_0; if (b == 0) return 0; int hi = x->m_8 - 1; int lo = 0; u32* a = x->m_12; ','u32 b = x->m_0; if (b == 0) return 0; u32* a = x->m_12; int lo = 0; int hi = x->m_8 - 1; '):
      for md in ('((hi - lo) >> 1) + lo','lo + ((hi - lo) >> 1)'):
        for en in ('int w = x->m_4; if (w >= 0 && *d < 0) *d = w; return 0;','if (x->m_4 >= 0 && *d < 0) *d = x->m_4; return 0;'):
            O.append(dc+'while (lo <= hi) { int m = '+md+'; '+z+' '+br+' } '+en)
H+='extern u8 g_012043a0_[];\nstatic inline const char* at(u32 b, u32 v) { u32 o = le(v); if (v == 0) return (char*)g_012043a0_; return (const char*)(o + b); }\n'
E('00a93978','Ix* x, const char* n, int* o, int* d','P2IxPKcPiS3_',O,'void*')
