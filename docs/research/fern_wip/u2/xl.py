exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
SM='struct Sm { u32 m_0, m_4; int m_8, m_12; };\n'
H=SY+DL+SM
p3='sgxps3ps3.c'
L1=EE(p3,385,'failed to semaphore mutex lock (%X)\\n','r'); L2=EE(p3,395,'failed to semaphore condition wait (%X)\\n','r'); L3=EE(p3,416,'failed to semaphore mutex unlock (%X)\\n','r')
O=[]
for c in ('Sm* s = (Sm*)p; if (!p) return 0;','if (!p) return 0; Sm* s = (Sm*)p;'):
 for w in ('if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s goto out; } } s->m_8--; k = 1; } else { if (s->m_8 > 0) { s->m_8--; k = 1; } } out:'%L2,'if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s break; } } } if (s->m_8 > 0) { s->m_8--; k = 1; }'%L2,'if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s goto out; } } } if (s->m_8 > 0) { s->m_8--; k = 1; } out:'%L2,'if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s goto out; } } } else if (s->m_8 <= 0) goto out; s->m_8--; k = 1; out:'%L2):
  O.append(c+' int k = 0; int r = sy2(102, s->m_0, 0); if (r) { %s return 0; } '%L1+w+' r = sy1(104, s->m_0); if (r) { %s } return k;'%L3)
G('00a93008','void* p, int w','Pvi',O,'int')
L1=EE(p3,432,'failed to semaphore mutex lock (%X)\\n','r'); L2=EE(p3,440,'failed to semaphore condition signal (%X)\\n','r'); L3=EE(p3,448,'failed to semaphore mutex unlock (%X)\\n','r')
O=[]
for c in ('Sm* s = (Sm*)p; if (!p) return;',):
 for m in ('int n = s->m_8 + 1; s->m_8 = n > s->m_12 ? s->m_12 : n;','int n = s->m_12; if (n >= s->m_8 + 1) n = s->m_8 + 1; s->m_8 = n;','s->m_8 = s->m_8 + 1 > s->m_12 ? s->m_12 : s->m_8 + 1;','s->m_8 = s->m_12 < s->m_8 + 1 ? s->m_12 : s->m_8 + 1;'):
  O.append(c+' int r = sy2(102, s->m_0, 0); if (r) { %s return; } '%L1+m+' r = sy1(108, s->m_4); if (r) { %s } r = sy1(104, s->m_0); if (r) { %s }'%(L2,L3))
G('00a90464','void* p','Pv',O)
g='struct Gp { union { char z[40]; s64 l; }; int m_40; u32 m_44; s64 m_48; int m_56, m_60, m_64; u32 m_68; int m_72, m_76; void* m_80; char y[4540]; }; %sGp g_01537780_; extern "C" { int fn_00aa5b28(const char*, ...); void fn_01059b08(u32); void fn_00aa47f0(void*); void fn_01059b88(); void fn_01059be8(s64); }\n'
O=[]
for e in ('','extern '):
 for a in ('if (g_01537780_.m_40) { if (g_01537780_.m_48) { if (g_0141b690_[0] & 4) fn_00aa5b28(" terminate audio thread (%X)\\n", g_01537780_.m_48); g_01537780_.m_56 = 1; sy2(44, g_01537780_.m_48, 0); } if (g_01537780_.m_64 && g_01537780_.m_68) { fn_01059be8(g_01537780_.m_72); sy2(129, g_01537780_.m_68, 0); } fn_01059b08(g_01537780_.m_44); fn_00aa47f0(g_01537780_.m_80); if (g_0141b690_[0] & 4) fn_00aa5b28(" quit libaudio\\n"); fn_01059b88(); __builtin_memset(&g_01537780_.m_40, 0, 264); }',):
  O.append((SY+DL+g%e,a))
G('00a906a4','','v',O)
S2='struct Sn { char z[16]; u8 m_16, m_17; s16 m_18; int m_20, m_24; char y[512]; int m_540; s64 m_544; }; extern "C" { Sn* fn_00a9c84c(int, const char*); double fn_00a95be4(int, int, s64, int, int); }\n'
H=SY+S2
O=[]
for rt in ('double',):
 for e0 in ('return 0.0;','return 0;'):
  O.append('Sn* s = fn_00a9c84c(id, "GetPlayTotalTime"); if (!s) %s switch (s->m_16) { case 0: return fn_00a95be4(s->m_18, s->m_20, s->m_544 - s->m_540, 0, s->m_17); case 3: return (double)(s->m_544 - s->m_540) / (double)s->m_24; case 1: case 2: case 4: return (double)(s->m_544 - s->m_540) / 48000.0; } %s'%(e0,e0))
  O.append('Sn* s = fn_00a9c84c(id, "GetPlayTotalTime"); if (s) { switch (s->m_16) { case 0: return fn_00a95be4(s->m_18, s->m_20, s->m_544 - s->m_540, 0, s->m_17); case 3: return (double)(s->m_544 - s->m_540) / (double)s->m_24; case 1: case 2: case 4: return (double)(s->m_544 - s->m_540) / 48000.0f; } } %s'%(e0))
G('00a9f534','int id','i',O,'double')
H=H.replace('u8 m_16','s8 m_16')
O=[]
for b in ('if (s->m_16 == 0) f = fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); else if (s->m_16 == 3) f = (double)s->m_544 / (double)s->m_24;','switch (s->m_16) { case 0: f = fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); break; case 3: f = (double)s->m_544 / (double)s->m_24; break; }','int k = s->m_16; if (k == 0) return fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); if (k == 3) return (double)s->m_544 / (double)s->m_24;'):
 O+=['float f = 0.0f; Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (s) { %s } return f;'%b,'Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); float f = 0.0f; if (!s) return f; %s return f;'%b,'float f = 0.0f; Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (!s) return 0.0f; %s return f;'%b]
G('00a9f65c','int id','i',O,'float')
