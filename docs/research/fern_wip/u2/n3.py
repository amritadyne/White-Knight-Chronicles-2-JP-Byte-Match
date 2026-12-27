exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
zz=open(__import__('os').environ['S']+'/u2/n2.py').read()
s=zz[zz.index("\nO=[]\nh0="):zz.index("\nh='struct Sx;")]; s=s.replace("+'struct Nd","+'struct Gv; struct Nd"); exec(s)
s=zz[zz.index("\nh=U('00a2e4f8'"):zz.index("\nh=U('00a2e6f8','u32')+U('00a3def8'")]; s=s.replace("h=U(","h='struct Cx;'+U("); exec(s)
O=[]
h=U('00a2e6f8','u32')+U('00a3def8','')+'struct En { u8 m_0; int m_4, m_8; char y[16]; void (*m_28)(int, void*, int); }; struct Gx { char z[1932]; En m_1932[256]; int m_10124; }; extern "C" { extern Gx g_01531688_[]; void* memset(void*, int, unsigned int); }\n'
for cf in ('u32','int','u64'):
 hh_=h+(X('void','00a3cf08','void*, u64'))
 for l in ('for (int i = 0; i < 256; i++) { En* e = &G.m_1932[i]; BB }','En* e = G.m_1932; for (int i = 0; i < 256; i++, e++) { BB }','for (En* e = G.m_1932; e != G.m_1932 + 256; e++) { BB }'):
  for c in ('u8 s = e->m_0; if (s == 1 || s == 2) e->m_0 = 4; else if (s != 4) continue;','u8 s = e->m_0; if (s == 1 || s == 2) { e->m_0 = 4; } if (s != 1 && s != 2 && s != 4) continue;'):
   if cf=='u32': O.append((hh_,('char b[16]; '+l.replace('BB',c+' fn_00a3cf08(b, ((u64)(u32)e->m_4 << 32) | (u32)e->m_8); if (e->m_28) { e->m_28(13, b, 0); e->m_28 = 0; } e->m_0 = 0;')+' if (G.m_10124) { u32 r = stub_00a2e6f8(stub_00a3def8()); if (r) return r; G.m_10124 = r; } memset(G.m_1932, 0, 8192); return 0;').replace('G.','g_01531688_[0].')))
go('00a32acc','','v',O,'u32',900)
O=[]
h='struct Sx; struct Ev { Sx* s; u32 a; }; struct E2 { Sx* s; int m_4, m_8, m_12, m_16; }; struct Sx { char z[1072]; int m_1072; char y[116]; void (*m_1192)(E2*); int m_1196; char x[72]; void (*m_1272[4])(Ev*); u32 m_1288[4]; u32 m_1304; }; extern "C" void* memset(void*, int, unsigned int);\nstatic inline void ev(Sx* s, int k) { if (s->m_1192) { E2 v; ZZ } }\nstatic inline void en(Sx* s) { Ev e; e.s = s; for (u32 i = 0; i < s->m_1304; i++) { e.a = s->m_1288[i]; s->m_1272[i](&e); } }\n'
SW='switch (t) { case 0: K(0); case 1: K(1); case 2: K(10); case 3: K(11); case 4: K(12); case 5: K(13); case 6: K(14); case 7: K(15); }'
for z in ('memset(&v, 0, 20); s->m_1072 = 4; v.m_8 = k; v.m_12 = 0; v.m_16 = s->m_1196; v.m_4 = 4; v.s = s; s->m_1192(&v);','memset(&v, 0, 20); v.s = s; v.m_4 = 4; v.m_8 = k; v.m_12 = 0; v.m_16 = s->m_1196; s->m_1072 = 4; s->m_1192(&v);'):
 O.append((h.replace('ZZ',z),'en(s); int k; %s ev(s, k);'%(SW.replace('K(','k = ').replace(')','; break').replace('switch (t; break','switch (t)').replace('; }',"; default: return; }"))))
 O.append((h.replace('ZZ',z),'Ev e; e.s = s; for (u32 i = 0; i < s->m_1304; i++) { e.a = s->m_1288[i]; s->m_1272[i](&e); } int k; %s ev(s, k);'%(SW.replace('K(','k = ').replace(')','; break').replace('switch (t; break','switch (t)').replace('; }',"; default: return; }"))))
 O.append((h.replace('ZZ',z),'en(s); %s'%(SW.replace('K(','ev(s, ').replace(')','); break').replace('switch (t); break','switch (t)'))))
go('00a30af4','Sx* s, u32 t','P2Sxj',O,'void',900)
