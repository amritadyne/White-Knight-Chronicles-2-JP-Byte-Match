import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
D=D0+'static const u16 mk_[16] = { '+', '.join(hex((1<<k)-1) for k in range(16))+' };\nstatic const u32 sb_[2] = { 1, 0 };\n'
O=[]
for x,q,ff,el,sw in itertools.product(['e = 150 - n - e;','e = -e - n + 150;','e = 150 - (e + n);'],['u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1;','f1 &= p[sb_[e]]; p[sb_[e]] ^= f1;'],['return (short)((p[0] & 0x7f) != 0 || p[1] != 0 ? 2 : 1);','return (p[0] & 0x7f) != 0 || p[1] != 0 ? 2 : 1;','if ((p[0] & 0x7f) != 0 || p[1] != 0) return 2; return 1;','return p[1] != 0 || (p[0] & 0x7f) != 0 ? 2 : 1;'],['','else '],['if (0 < e) { f1 |= p[1]; p[1] = 0; }']):
    O.append('u16 f1; short e = (p[0] & 0x7f80) >> 7; if (e == 255) '+ff+' '+el+'if ((p[0] & ~0x8000) == 0 && p[1] == 0) return 0; '+x+' if (e <= 0) return 0; if (23 < e) { p[0] &= 0x8000; p[1] = 0; return -1; } f1 = mk_[e & 15]; e >>= 4; '+q+' '+sw+' return f1 != 0 ? -1 : 0;')
G('00a790c0',D,'short f(u16* p, short n)','_Z1fPts',O)
G('00a790c0',D,'short f(float* px, short n)','_Z1fPfs',['u16* p = (u16*)px; '+o for o in O])
O=[]
co=dict(HU='43650000',LN='3fb8aa3b',C1='bf317216',C2='b3fbe8e8',P1='3c085413',Q0='3dccbf9e')
nt='x *= LN; short xc = (short)(x + (x < 0.0f ? -0.5f : 0.5f));';g='g = xc; g = (float)((p[0] + g * C1) + g * C2);'
for h,nt,g,w,pr,rd in itertools.product(['p[0] = x < -HU ? 0.0f : y;','if (x < -HU) y = 0.0f; p[0] = y;'],[nt,'float g = x * LN; short xc = (short)(g + (g < 0.0f ? -0.5f : 0.5f));'],[g,'g = xc; x = p[0] + g * C1; g = x + g * C2;'],['const float z = g * g; const float w = Q0 * z;','float z = g * g; float w = z * Q0;'],['g *= z * P1 + 0.5f;','g = g * (z * P1 + 0.5f);','g = (P1 * z + 0.5f) * g;'],['(w + g + 1.0) / (w - g + 1.0) * y','((double)w + g + 1.0) / ((double)w - g + 1.0) * y','(1.0 + ((double)w + g)) / (1.0 + ((double)w - g)) * (double)y']):
    O.append('float x = p[0]; if (x < -HU || y == 0.0f) { '+h+' return 0; } else if (HU < x) { p[0] = inf_.f; return 1; } else { '+('float g; ' if 'float g' not in nt else '')+nt+' '+g+' if (-eps_.f < g && g < eps_.f) p[0] = y; else { '+w+' '+pr+' p[0] = '+rd+'; } return fn_00bcdd10s(p, xc + e); }')
D=D0+'extern "C" short fn_00bcdd10s(float*, int);\n'
X('00a792f0','short f(float* p, float y, short e)','_Z1fPffs',O,**co)
