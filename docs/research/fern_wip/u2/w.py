import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
O=[]
for op,it in itertools.product(['i = ga_u16(y) ? 8 : 0; i = ga_u16(x) ? i | 6 : i;','u32 s = ga_u16(y) ? 8 : 0; i = ga_u16(x) ? s | 6 : s;','i = (ga_u16(y) ? 8 : 0) | (ga_u16(x) ? 6 : 0);','u32 s = ga_u16(y) ? 8 : 0; i = s; if (ga_u16(x)) i = s | 6;','if (ga_u16(y)) i = 8; else i = 0; if (ga_u16(x)) i |= 6;','i = (ga_u16(x) ? 6 : 0) | (ga_u16(y) ? 8 : 0);','i = ga_u16(y) ? 8 : 0; i ^= ga_u16(x) ? 6 : 0;','i = ga_u16(x) ? (ga_u16(y) ? 8 : 0) | 6 : (ga_u16(y) ? 8 : 0);','if (ga_u16(x)) i = (ga_u16(y) ? 8 : 0) | 6; else i = ga_u16(y) ? 8 : 0;','if (!ga_u16(x)) i = ga_u16(y) ? 8 : 0; else i = (ga_u16(y) ? 8 : 0) | 6;','i = ga_u16(y) ? (ga_u16(x) ? 14 : 8) : (ga_u16(x) ? 6 : 0);'],['u32','u16','int']):
    O.append((it+' i; float z; short ex = fn_00a791d4(&x); short ey = fn_00a791d4(&y); if (ex <= 0 && ey <= 0) { i = 0; if (sg2(y)) { y = -y; i = 8; } if (sg2(x)) { x = -x; i ^= 6; } if (x < y) { i ^= 2; z = x / y; } else z = ex == 0 ? 0.0f : y / x; } else if (ey == 2) return y; else if (ex == 2) return x; else { z = ex == ey ? 1.0f : 0.0f; %s if (ey == 1) i ^= 2; } return fn_00a79020(z, i);')%op)
G('00a778a0',D,'float f(float y, float x)','_Z1fff',O)
for a,ty,t,un,ld,m,nn in (('00a77e0c','double','fn_00a78f80','fn_00bcdce0','fn_00bcdcf0','_Z1fdd','nand_'),('00a78040','float','fn_00a791d4','fn_00bcdd00','fn_00bcdd10','_Z1fff','nanf_')):
    D=D0+'extern "C" { short fn_00bcdce0(short*, double*); void fn_00bcdcf0(double*, int); } extern const double nand_; extern const float nanf_;\n'
    O=[]
    F='f' if ty=='float' else ''
    IN='for (; 0 <= n; --n) { w = y; LD(&w, n); if (w <= x) { x -= w; break; } } '
    L=['for (w = y, UN(&yc, &w), n = 0; 0 <= n && (w = x, UN(&xc, &w)) != 0 && 0 <= (n = xc - yc); ) '+IN,
       'for (w = y, UN(&yc, &w), n = 0; 0 <= n; ) { w = x; if (UN(&xc, &w) == 0 || (n = xc - yc) < 0) break; '+IN+'}',
       'w = y; UN(&yc, &w); w = x; for (n = 0; 0 <= n && UN(&xc, &w) != 0 && 0 <= (n = xc - yc); w = x) '+IN,
       'w = y; UN(&yc, &w); w = x; while (UN(&xc, &w) != 0 && 0 <= (n = xc - yc)) { '+IN+' if (n < 0) break; w = x; }',
       'w = y; UN(&yc, &w); do { w = x; if (UN(&xc, &w) == 0 || (n = xc - yc) < 0) break; '+IN+' } while (0 <= n);']
    for l,rt in itertools.product(L,['return neg ? -x : x;','return neg == 0 ? x : -x;','TY r = x; if (neg) r = -x; return r;','w = x; if (neg) w = -w; return w;','if (neg) return -x; return x;']):
        O.append('TY w; short yc, xc; short ex = T(&x); short ey = T(&y); if (ex < 0 && ey < 0) { short n, neg; if (y < 0.0) y = -y; if (x < 0.0) { x = -x; neg = 1; } else neg = 0; LOOP RET } else if (ex == 2) return x; else if (ey == 2) return y; else if (ex == 1 || ey == 0) { fn_00a79240(0x20000000); return NAN; } else return x;'
         .replace('LOOP',l).replace('RET',rt).replace('T(&','%s(&'%t).replace('TY',ty).replace('UN',un).replace('LD',ld).replace('NAN',nn).replace('0.0)','0.0'+F+')'))
    G(a,D,'%s f(%s x, %s y)'%(ty,ty,ty),m,O)
O=[]
D=D0+'static const u16 mk_[16] = { '+', '.join(hex((1<<k)-1) for k in range(16))+' };\nstatic const int sb_[2] = { 1, 0 };\n'
for x,r,g,t,et,ff,z in itertools.product(['e = 150 - n - e;','e = -e - n + 150;','e = 150 - e - n;'],['return f1 != 0 ? -1 : 0;'],['if (e > 0) { f1 |= p[1]; p[1] = 0; }'],['p[0]','h'],['short','int'],['return (H & 0x7f) != 0 || p[1] != 0 ? 2 : 1;','if ((H & 0x7f) != 0 || p[1] != 0) return 2; else return 1;'],['return 0;']):
    O.append(('u16 h = p[0]; ' if t=='h' else '')+et+(' e = (H & 0x7f80) >> 7; if (e == 255) '+ff+' else if ((H & ~0x8000) == 0 && p[1] == 0) return 0; ').replace('H',t)+x+' if (e <= 0) return 0; else if (23 < e) { p[0] &= 0x8000; p[1] = 0; return -1; } else { u16 f1 = mk_[e & 15]; e >>= 4; u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1; '+g+' '+r+' }')
G('00a790c0',D,'short f(u16* p, int n)','_Z1fPti',O)
