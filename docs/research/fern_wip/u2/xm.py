exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
SM='struct Sm { u32 m_0, m_4; int m_8, m_12; };\n'
H=SY+DL+SM
p3='sgxps3ps3.c'
L1=EE(p3,385,'failed to semaphore mutex lock (%X)\\n','r'); L2=EE(p3,395,'failed to semaphore condition wait (%X)\\n','r'); L3=EE(p3,416,'failed to semaphore mutex unlock (%X)\\n','r')
O=[]
for c in ('Sm* s = (Sm*)p; if (!p) return 0;','if (!p) return 0; Sm* s = (Sm*)p;'):
 for w in ('if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s goto out; } } s->m_8--; k = 1; } else { if (s->m_8 > 0) { s->m_8--; k = 1; } } out:'%L2,'if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s break; } } } if (s->m_8 > 0) { s->m_8--; k = 1; }'%L2,'if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s goto out; } } } if (s->m_8 > 0) { s->m_8--; k = 1; } out:'%L2,'if (w) { while (s->m_8 <= 0) { r = sy2(107, s->m_4, 0); if (r) { %s goto out; } } } else if (s->m_8 <= 0) goto out; s->m_8--; k = 1; out:'%L2):
  O.append(c+' int k = 0; int r = sy2(102, s->m_0, 0); if (r) { %s return 0; } '%L1+w+' r = sy1(104, s->m_0); if (r) { %s } return k;'%L3)
G('00a93008','void* p, int w','Pvi',O,'int'); G('00a93008','Sm& p, int w','R2Smi',[o.replace('Sm* s = (Sm*)p;','Sm* s = &p;').replace('if (!p)','if (!&p)') for o in O]+[o.replace('Sm* s = (Sm*)p;','').replace('if (!p)','if (!&p)').replace('s->','p.') for o in O],'int')
L1=EE(p3,432,'failed to semaphore mutex lock (%X)\\n','r'); L2=EE(p3,440,'failed to semaphore condition signal (%X)\\n','r'); L3=EE(p3,448,'failed to semaphore mutex unlock (%X)\\n','r')
O=[]
for c in ('Sm* s = (Sm*)p; if (!p) return;',):
 for m in ('int n = s->m_8 + 1; s->m_8 = n > s->m_12 ? n : s->m_12;','int n = s->m_12; if (n < s->m_8 + 1) n = s->m_8 + 1; s->m_8 = n;','s->m_8 = s->m_12 < s->m_8 + 1 ? s->m_8 + 1 : s->m_12;','s->m_8 = s->m_12 >= s->m_8 + 1 ? s->m_12 : s->m_8 + 1;','int n = s->m_8 + 1; s->m_8 = n > s->m_12 ? s->m_12 : n;','int n = s->m_12; if (n >= s->m_8 + 1) n = s->m_8 + 1; s->m_8 = n;','s->m_8 = s->m_8 + 1 > s->m_12 ? s->m_12 : s->m_8 + 1;','s->m_8 = s->m_12 < s->m_8 + 1 ? s->m_12 : s->m_8 + 1;'):
  O.append(c+' int r = sy2(102, s->m_0, 0); if (r) { %s return; } '%L1+m+' r = sy1(108, s->m_4); if (r) { %s } r = sy1(104, s->m_0); if (r) { %s }'%(L2,L3))
G('00a90464','void* p','Pv',O); G('00a90464','Sm& p','R2Sm',[o.replace('Sm* s = (Sm*)p;','Sm* s = &p;').replace('if (!p)','if (!&p)') for o in O]+[o.replace('Sm* s = (Sm*)p;','').replace('if (!p)','if (!&p)').replace('s->','p.') for o in O])
S2='struct Sn { char z[16]; u8 m_16, m_17; s16 m_18; int m_20, m_24; char y[512]; int m_540; s64 m_544; }; extern "C" { Sn* fn_00a9c84c(int, const char*); double fn_00a95be4(int, int, s64, int, int); }\n'
H=SY+S2
H=H.replace('u8 m_16','s8 m_16; u8 m_1x').replace('m_1x, m_17','m_17')
O=[]
for b in ('if (s->m_16 == 0) f = fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); else if (s->m_16 == 3) f = (double)s->m_544 / (double)s->m_24;','switch (s->m_16) { case 0: f = fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); break; case 3: f = (double)s->m_544 / (double)s->m_24; break; }','int k = s->m_16; if (k == 0) return fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); if (k == 3) return (double)s->m_544 / (double)s->m_24;'):
 O+=['float f = 0.0f; Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (s) { %s } return f;'%b,'Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); float f = 0.0f; if (!s) return f; %s return f;'%b,'float f = 0.0f; Sn* s = fn_00a9c84c(id, "GetPlayCurTime"); if (!s) return 0.0f; %s return f;'%b]
G('00a9f65c','int id','i',O,'float')

H=DL+'struct Sn { char z[60]; char m_60[304]; s8 m_364[16]; } __attribute__((aligned(16))); extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6dcc(void*, int, int); }\n'
e=EE('sgxsnd.c',2639,'out of range channel (%d)\\n','c')
O=[]
for st in ('s8 m_364[16];','struct { s8 v; } m_364[16];','union { s8 v; u8 u; } m_364[16];'):
 for al in ('','__attribute__((aligned(16)))'):
  for q in ('int q = 0; if (v > -1) { q = v; if (v > 128) q = 128; }','int q = v; if (v <= -1) q = 0; else if (v > 128) q = 128;','int q = v < 0 ? 0 : v > 128 ? 128 : v;'):
   for g in ('if ((u32)c > 15) { %s return; } '%e,'if (c < 0 || c > 15) { %s return; } '%e):
    h=H.replace('s8 m_364[16];',st).replace('__attribute__((aligned(16)))',al)
    ac='.v' if 'm_364[16]' in st and '{' in st else ''
    O.append((h,'Sn* s = fn_00a9c84c(id, "SetChannelVolume"); if (!s) return; '+g+q+' s->m_364[c]'+ac+' = q; fn_00aa6dcc(s->m_60, 8, q);'))
    O.append((h.replace('void*, int, int)','void*, int)'),'Sn* s = fn_00a9c84c(id, "SetChannelVolume"); if (!s) return; '+g+q+' s->m_364[c]'+ac+' = q; fn_00aa6dcc(s->m_60, 8);'))
G('00a9ef9c','int id, int c, int v','iii',O)
