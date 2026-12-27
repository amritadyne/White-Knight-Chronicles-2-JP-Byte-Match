exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct Sx; struct Ev { Sx* s; u32 a; }; struct E2 { Sx* s; int m_4, m_8, m_12, m_16; }; struct Sx { char z[1072]; int m_1072; char y[116]; void (*m_1192)(E2*); int m_1196; char x[72]; void (*m_1272[4])(Ev*); u32 m_1288[4]; u32 m_1304; };\n'
SW='switch (t) { case 0: k = 0; break; case 1: k = 1; break; case 2: k = 10; break; case 3: k = 11; break; case 4: k = 12; break; case 5: k = 13; break; case 6: k = 14; break; case 7: k = 15; break; default: return; }'
O=[]
for z in ('s->m_1072 = 4; v.m_8 = k; v.m_12 = 0; v.m_16 = s->m_1196; v.m_4 = 4; v.s = s; s->m_1192(&v);','s->m_1072 = 4; v.s = s; v.m_4 = 4; v.m_16 = s->m_1196; v.m_12 = 0; v.m_8 = k; s->m_1192(&v);','v.s = s; v.m_4 = 4; v.m_8 = k; v.m_12 = 0; v.m_16 = s->m_1196; s->m_1072 = 4; s->m_1192(&v);'):
 for dc in ('Ev e;','E2 v; Ev e;','Ev e; E2 v;'):
  O.append((h,'%s e.s = s; for (u32 i = 0; i < s->m_1304; i++) { e.a = s->m_1288[i]; s->m_1272[i](&e); } int k; %s if (s->m_1192) { %s __builtin_memset(&v, 0, 20); %s }'%(dc,SW,'E2 v;' if dc=='Ev e;' else '',z)))
go('00a30af4','Sx* s, u32 t','P2Sxj',O,'void',900)
# 343e4
h=U('00a2e6f8','u32')+U('00a423b0','void*, void*, void*, void*, void*, void (*)(), void*')
h='struct Ow { char z[1092]; int m_1092; }; struct B16 { int v[4]; }; struct B12 { int v[3]; }; struct Rq { Ow* m_0; u8 m_4; int m_8; B16 m_12; B16 m_28; B12 m_44; u32 m_56; int y[2]; int m_68, m_72; }; struct St { u32 m_0; B16 m_4, m_20; B12 m_36; }; struct Ar { u8 a; Ow* b; St* c; };\n'+U('00a2e6f8','u32')+U('00a423b0','void*, int, int, u32, int, void (*)(), Ar*')+X('void','00a316d8','')
C='u32 e = stub_00a423b0(x, q->m_8, q->m_72, q->m_56, q->m_68, fn_00a316d8, &a);'
O=[]
for af in ('a.a = q->m_4 | 80; a.b = w; a.c = s;','a.b = w; a.a = q->m_4 | 80; a.c = s;'):
 for cp in ('s->m_4 = q->m_12; s->m_20 = q->m_28; s->m_36 = q->m_44;',):
  O.append((h,'Ow* w = q->m_0; if (!w) return 3; if (w->m_1092 == 4) return 14; %s Ar a; u32 e; if (q->m_56 > 1398) { %s %s } else { %s %s } if (e) { if (s->m_0) return s->m_0; s->m_0 = stub_00a2e6f8(e); } return s->m_0;'%(cp,af,C[4:],af.replace(' | 80',''),C[4:])))
  O.append((h,'Ow* w = q->m_0; if (!w) return 3; if (w->m_1092 == 4) return 14; %s Ar a; u32 e; if (q->m_56 > 1398) { %s %s } else { %s %s } if (e) { if (s->m_0 == 0) s->m_0 = stub_00a2e6f8(e); } return s->m_0;'%(cp,af,C[4:],af.replace(' | 80',''),C[4:])))
go('00a343e4','Rq* q, St* s, void* x','P2RqP2StPv',O,'u32',1300)
