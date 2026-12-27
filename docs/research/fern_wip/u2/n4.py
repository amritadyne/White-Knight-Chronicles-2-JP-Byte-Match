import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/n3.py').read(); T0=t; exec(t[:t.index("H='struct Wv")]); t=T0
H=LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
x=t[t.index("H=LE+'struct Tb"):t.index("E('00a950f4'")]
exec(x); H0=H
for nm,hd in (('A','struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[2]; E5 v[1]; };'),('B','struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[4]; E5 v[1]; };')):
    H=H0.replace('struct E5 { u32 m_0, m_4, m_8; }; struct T5 { u32 a[4]; E5 v[1]; };',hd)+'extern u8 g_012043a0_[];\nstatic inline const char* at(char* b, u32 v) { u32 o = le(v); if (v == 0) return ""; return b + o; }\n'
    fl='m_8' if nm=='A' else 'm_0'
    for a,n,m,c in (('00a96f20','FindConf','m_104','m_108'),('00a96fd8','FindBusParam','m_96','m_100')):
        O=[]
        if nm=='B': continue
        A='Rs* r = stub_00a93b0c(id, "%s"); if (!r) return 0; if (!r->M || k < 0 || k > r->C) return 0; E5* e = &r->M->v[k]; '%n
        for q in ('u32 v = e->m_8; char* b = r->m_20; u32 o = le(v); if (v == 0) return ""; return b + o;','return at(r->m_20, e->m_8);','return e->m_8 ? r->m_20 + le(e->m_8) : "";','char* s = r->m_20 + le(e->m_8); if (e->m_8 == 0) s = ""; return s;','u32 o = le(e->m_8); if (e->m_8 == 0) return ""; return r->m_20 + o;','char* b = r->m_20; if (e->m_8 == 0) return ""; return b + le(e->m_8);','char* b = r->m_20; u32 v = e->m_8; u32 o = le(v); const char* q = ""; if (v != 0) q = b + o; return q;','char* b = r->m_20; u32 o = le(e->m_8); if (o == 0) return ""; return b + o;'):
            O.append((A+q).replace('M',m).replace('r->C','r->'+c+' - 1'))
        E(a,'int id, int k','ii',O,'const char*')
H=H0+'struct E8 { u32 m_0, m_4; }; struct S1 { u32 a, m_4; u32 m_8[1]; };\n'
O=[]
A='Rs* r = stub_00a93b0c(id, "FindSeq"); if (!r) return 0; if (!r->m_52 || k < 0 || k > r->m_56 - 1) return 0; int o = le(r->m_52->v[k]); '
for q in ('if (o == 0) return 0; char* b = r->m_20; if (j < 0) return 0; S1* s = (S1*)(b + o); if (j > (int)le(s->m_4) - 1) return 0; int q = le(s->m_8[j]); if (q == 0) return 0; return b + q;','if (o == 0) return 0; char* b = r->m_20; if (j < 0) return 0; S1* s = (S1*)(b + o); if (j > (int)le(s->m_4) - 1) return 0; int q = le(s->m_8[j]); if (q == 0) return 0; return r->m_20 + q;','if (o == 0) return 0; S1* s = (S1*)(r->m_20 + o); if (j < 0) return 0; if (j > (int)le(s->m_4) - 1) return 0; int q = le(s->m_8[j]); if (q == 0) return 0; return r->m_20 + q;','if (o == 0) return 0; char* b = r->m_20; S1* s = (S1*)(b + o); if (j < 0) return 0; if (j > (int)le(s->m_4) - 1) return 0; int q = le(s->m_8[j]); if (q == 0) return 0; return b + q;'):
    O.append(A+q)
E('00a95188','int id, int k, int j','iii',O,'char*')
H=H0.replace('T2* m_60','TE* m_60').replace('struct Rs {','struct E8 { u32 m_0, m_4; }; struct TE { u32 a[2]; E8 v[1]; }; struct Rs {')
B='if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { if (o) *o = r->m_20 + le(e->m_4); c++; %s } '
E('00a949cc','int id, char** o, int bit, const char* n','iPPciPKc',[p+'int c = 0; '+q for p in ('Rs* r = stub_00a93b0c(id, n); if (!r) return 0; if (!r->m_60) return 0; ','Rs* r = stub_00a93b0c(id, n); if (!r || !r->m_60) return 0; ') for q in ('E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++) { '+B%''+'o++; } return c;','E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++) { '+(B%'').replace('*o = ','o[i] = ')+' } return c;','for (int i = 0; i < r->m_64; i++) { E8* e = &r->m_60->v[i]; '+(B%'').replace('*o = ','o[i] = ')+' } return c;','for (int i = 0; i < r->m_64; i++) { E8* e = &r->m_60->v[i]; '+(B%'')+' o++; } return c;','E8* e = r->m_60->v; for (int i = 0; i < r->m_64; i++, e++, o++) { '+B%''+' } return c;')],'int')
H=LE+'struct Ck { u32 m_0, m_4; }; struct Wq { u32 a, b, m_8; };\n'
bd='Ck* c = (Ck*)((char*)p + i); i += 8; if (le(c->m_0) == id) { if (n) *n = le(c->m_4); return (char*)p + i; } i += le(c->m_4);'
O=[]
for zt in ('int','u32'):
  for it in ('int','u32'):
    for l in ('Z z = le(p->m_8); I i = 16; while (z > i) { BD } T','I i = 16; while ((int)le(p->m_8) > (int)i) { BD } T','I i = 16; Z z = le(p->m_8); while (i < z) { BD } T','Z z = le(p->m_8); I i = 16; goto t; l: { BD } t: if (i < z) goto l; T','I i = 16; for (;;) { Z z = le(p->m_8); if (i >= z) break; BD } T'):
        O.append(l.replace('Z z',zt+' z').replace('I i',it+' i').replace('BD',bd).replace(' T',' if (n) *n = 0; return 0;'))
E('00a93654','Wq* p, u32 id, u32* n','P2WqjPj',O,'char*')
