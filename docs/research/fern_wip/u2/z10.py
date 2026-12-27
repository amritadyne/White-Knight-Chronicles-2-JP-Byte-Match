exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=DL+SY+'''struct Jb { char z[512]; char m_512[24]; u32 m_536; u8 m_540; char z2[19707]; void* m_20248; }; struct Gs { u32 m_0; }; struct Ma { int p, r; char n[8]; }; struct Ea { int p, t; char n[8]; };
extern "C" { extern Gs g_01537780_; %s fn_00aa6780(int, int); int fn_0105afe8(void*, Ma*); int fn_01059468(u32, u32, u8*, int); void fn_00aa5b28(const char*, ...); }
'''+stub('void','stub_00a92690','Jb*, int')
e0=EE('sgxps3ps3.c',799,"can't allocate module buffer\\n"); e1=EE('sgxps3ps3.c',813,'failed to create mutex (%X)\\n','r'); e2=EE('sgxps3ps3.c',823,'failed to create event queue (%X)\\n','r'); e3=EE('sgxps3ps3.c',829,'failed to create event port (%X)\\n','r')
O=[]
for rt in ('int','char*'):
 for dl in (('','Ma m; ','Ea e; '),('Ea e; Ma m; ','',''),('Ma m; Ea e; ','','')):
  for m1 in ('m.p = 2; m.r = 32; m.n[0] = 0;','m.r = 32; m.n[0] = 0; m.p = 2;'):
   for al in ('int q = (int)fn_00aa6780(20480, 1); if (!q) { %s return 0; } j = (Jb*)((q + 127) & ~127); j->m_20248 = (void*)q;'%e0,'char* q = (char*)fn_00aa6780(20480, 1); if (!q) { %s return 0; } j = (Jb*)(((u32)q + 127) & ~127); j->m_20248 = q;'%e0):
    O.append((t%rt,(dl[0]+'Jb* p = j; if (!j) { %s } '+dl[1]+'%s int r = fn_0105afe8(j->m_512, &m); if (r) { %s goto x; } { '+dl[2]+'e.p = 2; e.t = 1; e.n[0] = 0; int r = sy4(128, (u32)&j->m_536, (u32)&e, 0, 1); if (r) { %s goto x; } } { int r = fn_01059468(g_01537780_.m_0, j->m_536, &j->m_540, 1); if (r) { %s goto x; } } if (g_0141b690_[0] & 4) fn_00aa5b28(" created SOC job (%%X,%%d,%%X,%%d)\\n", j, 20480, j->m_536, j->m_540); return j; x: stub_00a92690(j, p == 0); return 0;')%(al,m1,e1,e2,e3)))
G('00a931a4','Jb* j','P2Jb',O,'Jb*',w=1500)
