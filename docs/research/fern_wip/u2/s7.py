import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s6.py').read(); T6s=t; exec(t[:t.index("V3('00a9b758'")]); t=T6s
BQ0=BQ; BQ=BQ.replace('Nd m_20; int m_36, m_40, m_44; }; struct Tk','Nd m_20; float m_36, m_40, m_44; }; struct Tk')
I2='ini(&s->m_20); s->m_12 = 1; s->m_16 = p; s->m_44 = 0; s->m_36 = 0; s->m_40 = 0;'
I3='s->m_12 = 1; s->m_16 = p; s->m_44 = 0; s->m_36 = 0; s->m_40 = 0; ini(&s->m_20);'
V3('00a9b758','void* p','Pv',['Sq* s = (Sq*)nx(&g_01538acc_.m_20); if (!s) { %s return -1; } %s unl(s); ins(s, &g_01538acc_.m_4); return s->m_8;'%(LG2('sgxseq.c',268,'empty sequence slot\\n'),i) for i in (I2,I3,I2.replace('ini(&s->m_20);','Nd* q = &s->m_20; ini(q);'))]+['Nd* s0 = g_01538acc_.m_20.m_4; Sq* s; if (s0->m_8 >= 0) s = (Sq*)s0; else s = 0; if (!s) { %s return -1; } %s unl(s); ins(s, &g_01538acc_.m_4); return s->m_8;'%(LG2('sgxseq.c',268,'empty sequence slot\\n'),I2)],'int')
H=BQ%'extern '
E('00a98158','Tk* s, int k, int v','P2Tkii',[('if (k == -1) { s->m_85 = 1; return 1; } if (k == -2) { s->m_72 = v; s->m_76 = 0; return 1; } if (k < 0 || k > s->m_68 - 1) { %s return 1; } X; return 0;'%LOG('sgxseq.c',1156,'out of range jump (%d)\\n','k')).replace('X',x) for x in ('s->m_72 = k + s->m_64','int b = s->m_64; s->m_72 = b + k','s->m_72 = (int)((u32)s->m_64 + (u32)k)')],'int')
H='struct Cm { int m_0, m_4, m_8; int z[13]; };\n'+stub('int','stub_00a97dfc','void*, u8*, int')+stub('void','stub_00a988d8','void*, Cm*')
E('00a98998','void* s, u8* p, int k, int v','PvPhii',['int c = stub_00a97dfc(s, p, k); Cm m; if (v) { m.m_0 = 2; m.m_4 = c; m.m_8 = 1; stub_00a988d8(s, &m); } else { m.m_0 = 4; m.m_4 = c; m.m_8 = v; stub_00a988d8(s, &m); }','int c = stub_00a97dfc(s, p, k); if (v) { Cm m; m.m_0 = 2; m.m_4 = c; m.m_8 = 1; stub_00a988d8(s, &m); } else { Cm m; m.m_0 = 4; m.m_4 = c; m.m_8 = v; stub_00a988d8(s, &m); }','int c = stub_00a97dfc(s, p, k); if (v) { Cm m; m.m_4 = c; m.m_0 = 2; m.m_8 = 1; stub_00a988d8(s, &m); } else { Cm m; m.m_4 = c; m.m_0 = 4; m.m_8 = v; stub_00a988d8(s, &m); }','int c = stub_00a97dfc(s, p, k); if (v == 0) { Cm m; m.m_0 = 4; m.m_4 = c; m.m_8 = 0; stub_00a988d8(s, &m); } else { Cm m; m.m_0 = 2; m.m_4 = c; m.m_8 = 1; stub_00a988d8(s, &m); }'])
H=BQ%'extern '+'extern "C" { int fn_00a79c40(int); int fn_00a79c78(int); }\n'+stub('int','stub_00a99098','void*, Tk*, int')+stub('int','stub_00a9a2cc','void*, Tk*, int')
for a,g in (('00a99b94','stub_00a99098'),('00a9b474','stub_00a9a2cc')):
  E(a,'void* s, Tk* t, int n','PvP2Tki',['while (!t->m_85 && t->m_76 <= 0 && fn_00a79c40(t->m_28) > 0) { if (!G(s, t, 0)) return; } if (fn_00a79c78(t->m_28)) { t->m_85 = 1; return; } if (t->m_76 > 0) t->m_76 -= n;'.replace('G(',g+'('),'while (!t->m_85 && t->m_76 <= 0 && fn_00a79c40(t->m_28) > 0) { if (!G(s, t, 0)) return; } if (fn_00a79c78(t->m_28)) t->m_85 = 1; else if (t->m_76 > 0) t->m_76 -= n;'.replace('G(',g+'(')])
i=t.index("H=E0+'struct Rs {"); j=t.index("E('00a93b0c'"); exec(t[i:j]); k=t.index("H+=stub('Rs*','stub_00a93b0c'"); l=t.index("E('00a967a8'"); exec(t[k:l])
H+='static inline int bz(Rs* s) { return s->m_408 > 0; } static inline int b2(Rs* s) { return s->m_408 > 0 ? 1 : 0; } static inline u32 b3(Rs* s) { return s->m_408 > 0; } static inline long long b4(Rs* s) { return s->m_408 > 0; }\n'
O=[]
for b in ('bz(s)','b2(s)','b3(s)','b4(s)'):
  for q in ('int r = 0; if (s) { r = B; if (w) while (r) { fn_00aa5524(0.0f); us(100); r = B; } } return r;','if (!s) return 0; int r = B; if (w) { while (r != 0) { fn_00aa5524(0.0f); us(100); r = B; } } return r;','if (!s) return 0; int r; for (;;) { r = B; if (!w || !r) break; fn_00aa5524(0.0f); us(100); } return r;','if (!s) return 0; if (!w) return B; int r; while ((r = B) != 0) { fn_00aa5524(0.0f); us(100); } return r;','if (!s) return 0; int r = B; while (w && r) { fn_00aa5524(0.0f); us(100); r = B; } return r;'):
    O.append('Rs* s = stub_00a93b0c(id, "SyncUse"); '+q.replace('B',b))
E('00a96098','int id, int w','ii',O,'int')
SN0=open(S+'/u2/p1.py').read(); exec(SN0[SN0.index("SN='typedef"):SN0.index("F='\"d:")])
H=SN+stub('double','stub_00a95be4','int, int, s64, int, int').replace('double r; __asm__ volatile ("" : "=r"','double r; __asm__ volatile ("" : "=f"')
E('00a9f534','int id','i',['Sn* s = fn_00a9c84c(id, "GetPlayTotalTime"); if (s) { switch (s->m_16) { case 0: return stub_00a95be4(s->m_18, s->m_20, s->m_544 - s->m_540, 0, s->m_17); case 3: return (double)(s->m_544 - s->m_540) / s->m_24; case 1: case 2: case 4: break; } } return 0.0;','Sn* s = fn_00a9c84c(id, "GetPlayTotalTime"); if (!s) return 0.0; switch (s->m_16) { case 0: return stub_00a95be4(s->m_18, s->m_20, s->m_544 - s->m_540, 0, s->m_17); case 1: return 0.0; case 2: return 0.0; case 3: return (double)(s->m_544 - s->m_540) / s->m_24; case 4: return 0.0; } return 0.0;'],'double')
H=SN+stub('void','stub_00a9db64','Sn*, int')
C='if (v < -4096) v = -4096; else if (v > 4096) v = 4096; '
C2='int q = -4096; if (v >= -4096) { q = v; if (v > 4096) q = 4096; } '
R='fn_00a92520(); if (t > 0.0f) { s->m_46 = s->m_42; s->m_48 = 0.0f; s->m_44 = V; s->m_52 = t; } else { s->m_42 = V; s->m_52 = 0.0f; s->m_48 = 0.0f; stub_00a9db64(s, 0); } if (k) s->m_385 = 1; fn_00a91634();'
E('00a9e044','Sn* s, int v, float t, int k','P2Snifi',[C+R.replace('V','v'),C2+R.replace('V','q'),'int q; if (v < -4096) q = -4096; else if (v > 4096) q = 4096; else q = v; '+R.replace('V','q'),'short q = v < -4096 ? -4096 : v > 4096 ? 4096 : v; '+R.replace('V','q')])
