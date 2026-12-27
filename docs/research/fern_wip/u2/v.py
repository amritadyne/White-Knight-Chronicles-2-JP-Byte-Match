import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
O=[]
SG=['ga_int','ga_u32','sg2','sg9','sga','sgb','ga_u16','ga_s16','ga_bool']
for s,q,it in itertools.product(SG,['(((u16*)&Q)[0] & 0x8000)','ga_u16(Q)','gb_u16(Q)'],['u32','int']):
    a,b=(q.replace('Q','y'),q.replace('Q','x'))
    O.append((it+' i; float z; short ex = fn_00a791d4(&x); short ey = fn_00a791d4(&y); if (ex <= 0 && ey <= 0) { i = 0; if (%s(y)) { y = -y; i = 8; } if (%s(x)) { x = -x; i ^= 6; } if (x < y) { i ^= 2; z = x / y; } else z = ex == 0 ? 0.0f : y / x; } else if (ey == 2) return y; else if (ex == 2) return x; else { z = ex == ey ? 1.0f : 0.0f; i = %s ? 8 : 0; if (%s) i |= 6; if (ey == 1) i ^= 2; } return fn_00a79020(z, i);')%(s,s,a,b))
G('00a778a0',D,'float f(float y, float x)','_Z1fff',O)
for a,ty,t,un,ld,m,nn in (('00a77e0c','double','fn_00a78f80','fn_00bcdce0','fn_00bcdcf0','_Z1fdd','nand_'),('00a78040','float','fn_00a791d4','fn_00bcdd00','fn_00bcdd10','_Z1fff','nanf_')):
    D=D0+'extern "C" { short fn_00bcdce0(short*, double*); void fn_00bcdcf0(double*, int); } extern const double nand_; extern const float nanf_;\n'
    O=[]
    F='f' if ty=='float' else ''
    A='w = y; UN(&yc, &w); '
    L=[A+'for (n = 0; n >= 0; ) { w = x; if (UN(&xc, &w) == 0) break; n = xc - yc; for (; n >= 0; --n) { w = y; LD(&w, n); if (w <= x) { x -= w; break; } } }',
       A+'for (n = 1; n >= 0; ) { w = x; if (UN(&xc, &w) == 0) break; for (n = xc - yc; n >= 0; --n) { w = y; LD(&w, n); if (w <= x) { x -= w; break; } } }',
       A+'for (n = 0; 0 <= n && (w = x, UN(&xc, &w)) != 0 && 0 <= (n = xc - yc); ) for (; 0 <= n; --n) { w = y; LD(&w, n); if (w <= x) { x -= w; break; } }',
       A+'for (;;) { w = x; if (UN(&xc, &w) == 0) break; n = xc - yc; if (n < 0) break; for (; n >= 0; --n) { w = y; LD(&w, n); if (w <= x) { x -= w; break; } } if (n < 0) break; }']
    for l,rt,nt in itertools.product(L,['return neg ? -x : x;','if (neg) x = -x; return x;'],['short n, neg;','int n; short neg;']):
        O.append('TY w; short yc, xc; short ex = T(&x); short ey = T(&y); if (ex < 0 && ey < 0) { NN if (y < 0.0) y = -y; if (x < 0.0) { x = -x; neg = 1; } else neg = 0; LOOP RET } else if (ex == 2) return x; else if (ey == 2) return y; else if (ex == 1 || ey == 0) { fn_00a79240(0x20000000); return NAN; } else return x;'
         .replace('LOOP',l).replace('RET',rt).replace('NN',nt).replace('T(&','%s(&'%t).replace('TY',ty).replace('UN',un).replace('LD',ld).replace('NAN',nn).replace('0.0)','0.0'+F+')'))
    G(a,D,'%s f(%s x, %s y)'%(ty,ty,ty),m,O)
O=[]
D=D0+'struct Tb { u16 m[16]; int sub[2]; }; extern const Tb tb_; extern const u16 mk_[16]; extern const int sb_[2];\n'
for sub,x,r,g in itertools.product(['tb_.sub[e]'],['e = 150 - n - e;','e = 150 - (n + e);','e = -e - n + 150;','e -= -n; e = 150 - e;'],['return f1 != 0 ? -1 : 0;'],['if (e > 0) { f1 |= p[1]; p[1] = 0; }','for (; 0 < e; --e) { f1 |= p[1]; p[1] = 0; }']):
  for t in ('p[0]','h'):
   for et in ('short','int'):
    O.append(('u16 h = p[0]; ' if t=='h' else '')+et+' e = (H & 0x7f80) >> 7; if (e == 255) return (H & 0x7f) != 0 || p[1] != 0 ? 2 : 1; else if ((H & ~0x8000) == 0 && p[1] == 0) return 0; '.replace('H',t)+x+' if (e <= 0) return 0; else if (23 < e) { p[0] &= 0x8000; p[1] = 0; return -1; } else { u16 f1 = tb_.m[e & 15]; e >>= 4; u16* q = &p[SB]; f1 &= *q; *q ^= f1; '.replace('SB',sub)+g+' '+r+' }')
G('00a790c0',D,'short f(u16* p, int n)','_Z1fPti',O)
