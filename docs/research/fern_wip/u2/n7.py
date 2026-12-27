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
A='Rs* r = stub_00a93b0c(id, n); '
O=[]
for h in ('if (!r) return 0; if (!r->m_60) return 0; ','if (!r || !r->m_60) return 0; '):
    for q in ('int c = 0; int i = 0; if (r->m_64 <= 0) return 0; E8* e = r->m_60->v; do { B e++; } while (++i < r->m_64); return c;','int c = 0; if (r->m_64 > 0) { E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++) { B } } return c;','int c, i; E8* e = r->m_60->v; for (i = c = 0; i < r->m_64; i++, e++) { B } return c;','int c, i; E8* e = r->m_60->v; for (c = i = 0; i < r->m_64; i++, e++) { B } return c;','E8* e = r->m_60->v; int c = 0; int k = r->m_64; for (int i = 0; i < k; i++, e++) { B } return c;','int k = r->m_64; int c = 0; E8* e = r->m_60->v; for (int i = 0; i < k; i++) { B e++; } return c;','E8* e = r->m_60->v; int c = 0; int i = 0; while (i < r->m_64) { B i++; e++; } return c;'):
        O.append(A+h+q.replace('B ',B))
O.append(A+'int c = 0; if (r && r->m_60) { E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++) { '+B+'} } return c;')
E('00a949cc','int id, char** o, int bit, const char* n','iPPciPKc',O,'int')
H=LE+'struct Ix { u32 m_0; int m_4, m_8; u32* m_12; void* m_16; }; extern "C" int fn_00bc97a0(const char*, const char*);\n'
O=[]
for z in ('const char* s; int c = CMP(at(b, x->m_12[m]), n);','u32 v = x->m_12[m]; u32 q = le(v); const char* s; if (v == 0) s = ""; else s = (const char*)(q + b); int c = CMP(s, n);','u32 v = x->m_12[m]; char* q = (char*)le(v); const char* s; if (v == 0) s = ""; else s = q + b; int c = CMP(s, n);'):
  for br in ('if (c > 0) hi = m - 1; else if (c < 0) lo = m + 1; else { *o = m; return x->m_16; }','if (c == 0) { *o = m; return x->m_16; } if (c > 0) hi = m - 1; else lo = m + 1;','if (c < 0) lo = m + 1; else if (c > 0) hi = m - 1; else { *o = m; return x->m_16; }','if (c > 0) { hi = m - 1; continue; } lo = m + 1; if (c < 0) continue; *o = m; return x->m_16;','if (c > 0) { hi = m - 1; } else { lo = m + 1; if (c >= 0) { *o = m; return x->m_16; } }','if (c < 0) { lo = m + 1; continue; } if (c > 0) { hi = m - 1; continue; } *o = m; return x->m_16;'):
    O.append('u32 b = x->m_0; if (b == 0) return 0; int lo = 0; int hi = x->m_8 - 1; while (lo <= hi) { int m = ((hi - lo) >> 1) + lo; '+z.replace('CMP','fn_00bc97a0')+' '+br+' } int w = x->m_4; if (w >= 0 && *d < 0) *d = w; return 0;')
H+='extern u8 g_012043a0_[];\nstatic inline const char* at(u32 b, u32 v) { u32 o = le(v); if (v == 0) return (char*)g_012043a0_; return (const char*)(o + b); }\n'
E('00a93978','Ix* x, const char* n, int* o, int* d','P2IxPKcPiS3_',O,'void*')
