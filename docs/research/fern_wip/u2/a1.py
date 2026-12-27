import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
E='extern "C" { int fn_00a79834(int); int* fn_00bcdd20(); void fn_00a7995c(const u32*); void fn_00a79998(u32*); double fn_00a79920(int); }\n'
D=E
X('00a79240','void f(int e)','_Z1fi',['if (e & 0x18000000) e |= 0x2000000; fn_00a79834(e); if (e & 0x24000000) *fn_00bcdd20() = 0x8001001b; else if (e & 0x18000000) *fn_00bcdd20() = 0x8001001c;'])
X('00a79834','int f(int e)','_Z1fi',[x.replace('V','u32 v') for x in ['int m; if ((m = e & 0x3e000000) != 0) { V; if (e & 0x20000000) m |= 0x400; fn_00a79998(&v); v |= m; fn_00a7995c(&v); if (v & 0xf8) fn_00a79920(m); } return 0;','int m = e & 0x3e000000; if (m == 0) return 0; if (e & 0x20000000) m |= 0x400; V; fn_00a79998(&v); v |= m; fn_00a7995c(&v); if (v & 0xf8) fn_00a79920(m); return 0;','int m = e & 0x3e000000; if (m == 0) return 0; V; if (e & 0x20000000) { m = (e & 0x1e000000) | 0x20000400; } fn_00a79998(&v); v |= m; fn_00a7995c(&v); if (v & 0xf8) fn_00a79920(m); return 0;']])
# _Dint
D='static const u16 mk_[16] = { '+', '.join(hex((1<<k)-1) for k in range(16))+' };\nstatic const u32 sb_[4] = { 3, 2, 1, 0 };\n'
N='(p[0] & 0xf) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0'
Zz='((p[0] & ~0x8000) == 0 && p[1] == 0 && p[2] == 0 && p[3] == 0)'
O=[]
src=open([S+'/gm/u2_00a790c0.cpp'][0]).read(); print(src[-900:])
for f,sw,ret in itertools.product(['if (%s) Q2; ELSE Q1;'%N,'Q(%s ? 2 : 1);'%N,'if ((p[0] & 0xf) == 0 && p[1] == 0 && p[2] == 0 && p[3] == 0) Q1; ELSE Q2;'],['switch (e) { case 3: f1 |= p[1]; p[1] = 0; case 2: f1 |= p[2]; p[2] = 0; case 1: f1 |= p[3]; p[3] = 0; }'],[0,1,2]):
  for w in ['if (e == 2047) { F } ELSE { Z }','if (e != 2047) { Z } ELSE { F }','switch (e) { case 2047: F break; default: Z }']:
   for z in ['if %s Q0; ELSE { B }'%Zz,'if (!%s) { B } ELSE Q0;'%Zz]:
    s=w.replace('Z',z).replace('B','e = -e - n + 1075; if (e <= 0) Q0; ELSE if (52 < e) { p[0] &= 0x8000; p[1] = 0; p[2] = 0; p[3] = 0; QM; } ELSE { f1 = mk_[e & 15]; e >>= 4; u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1; SW Q(f1 != 0 ? -1 : 0); }').replace('SW',sw).replace('F',f)
    if ret==1: s='short r; '+s.replace('Q0','r = 0').replace('QM','r = -1').replace('Q1','r = 1').replace('Q2','r = 2').replace('Q(','r = (').replace('ELSE','else')+' return r;'
    else: s=s.replace('Q0','return 0').replace('QM','return -1').replace('Q1','return 1').replace('Q2','return 2').replace('Q(','return (').replace('ELSE','else' if ret==0 else '')
    O.append('u16* p = (u16*)px; u16 f1; short e = (p[0] & 0x7ff0) >> 4; '+s)
G('00a78df4',D,'short f(double* px, short n)','_Z1fPds',O)
# tanf
D=D0+'extern "C" float fn_00a78040(float, float);\n'
O=[]
for q,rg,pp,qq,ret in itertools.product(['long q = (int)(g + (g > 0.0f ? 0.5f : -0.5f));','long q = (int)(0.0f < g ? g + 0.5f : g - 0.5f);','int q = (int)(0.0f < g ? g + 0.5f : g - 0.5f);'],['g = (x + (float)q * R1) + (float)q * R2;','g = x + (float)q * R1; g = g + (float)q * R2;'],['float z = g * g; g = g * z * P0 + g;','float z = g * g; g += g * z * P0;'],['float w = (z * Q0 - Q1) * z + 1.0f;'],['return q & 1 ? -w / g : g / w;','if (q & 1) return -w / g; return g / w;']):
    O.append('float g; switch (fn_00a791d4(&x)) { case 2: case 0: return x; case 1: fn_00a79240(0x20000000); return nan_.f; default: if (x < -40.7 || 40.7 < x) x = fn_00a78040(x, TP); g = x * TI; '+q+' '+rg+' if (-eps_.f < g && g < eps_.f) return q & 1 ? -1.0f / g : g; '+pp+' '+qq+' '+ret+' }')
X('00a78c70','float f(float x)','_Z1ff',O,TP='40c90fdb',TI='3f22f983',R1='bfc90fda',R2='b3a22169',Q0='3c1f166d',Q1='3edbb51e',P0='bdc42983')
