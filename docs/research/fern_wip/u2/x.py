import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
D=D0+'static const u16 mk_[16] = { '+', '.join(hex((1<<k)-1) for k in range(16))+' };\nstatic const int sb_[2] = { 1, 0 };\n'
O=[]
for x,rt,t,et,ff,le in itertools.product(['e = 150 - n - e;','e = -e - n + 150;','e = 150 - (e + n);'],['short','int'],['p[0]','h'],['short','int','u16'],['r = (H & 0x7f) != 0 || p[1] != 0 ? 2 : 1;','if ((H & 0x7f) != 0 || p[1] != 0) r = 2; else r = 1;','if ((H & 0x7f) == 0 && p[1] == 0) r = 1; else r = 2;'],['r = f1 != 0 ? -1 : 0;','r = -1; if (f1 == 0) r = 0;']):
    if et=='u16' and 'h' not in t: continue
    e2='short e' if et=='u16' else et+' e'
    O.append(rt+' r; '+('u16 h = p[0]; ' if t=='h' else '')+e2+(' = (H & 0x7f80) >> 7; if (e == 255) { '+ff+' } else if ((H & ~0x8000) == 0 && p[1] == 0) r = 0; else { ').replace('H',t)+x+' if (e <= 0) r = 0; else if (23 < e) { p[0] &= 0x8000; p[1] = 0; r = -1; } else { u16 f1 = mk_[e & 15]; e >>= 4; u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1; if (e > 0) { f1 |= p[1]; p[1] = 0; } '+le+' } } return r;')
G('00a790c0',D,'short f(u16* p, int n)','_Z1fPti',O)
for a,ty,t,un,ld,m,nn in (('00a77e0c','double','fn_00a78f80','fn_00bcdce0','fn_00bcdcf0','_Z1fdd','nand_'),('00a78040','float','fn_00a791d4','fn_00bcdd00','fn_00bcdd10','_Z1fff','nanf_')):
    D=D0+'extern "C" { short fn_00bcdce0(short*, double*); void fn_00bcdcf0(double*, int); } extern const double nand_; extern const float nanf_;\n'
    O=[]
    F='f' if ty=='float' else ''
    IN='for (; 0 <= n; --n) { w = y; LD(&w, n); if (w <= x) { XX break; } } '
    L=['w = y; UN(&yc, &w); w = x; for (n = 0; 0 <= n && UN(&xc, &w) != 0 && 0 <= (n = xc - yc); w = x) '+IN,
       'for (w = y, UN(&yc, &w), w = x, n = 0; 0 <= n && UN(&xc, &w) != 0 && 0 <= (n = xc - yc); w = x) '+IN,
       'w = y; UN(&yc, &w); for (w = x; UN(&xc, &w) != 0 && 0 <= (n = xc - yc); w = x) { '+IN+' if (n < 0) break; }',
       'w = y; UN(&yc, &w); for (w = x; UN(&xc, &w) != 0; w = x) { n = xc - yc; if (n < 0) break; '+IN+' if (n < 0) break; }',
       'w = y; UN(&yc, &w); n = 0; for (w = x; 0 <= n && UN(&xc, &w) != 0; w = x) { n = xc - yc; if (n < 0) break; '+IN+' }']
    for l,rt,xx in itertools.product(L,['return neg ? -x : x;','TY r = x; if (neg) r = -x; return r;','return neg == 0 ? x : -x;','return (neg == 0) ? (TY)x : (TY)-x;'],['x -= w;','x = x - w;']):
        O.append('TY w; short yc, xc; short ex = T(&x); short ey = T(&y); if (ex < 0 && ey < 0) { short n, neg; if (y < 0.0) y = -y; if (x < 0.0) { x = -x; neg = 1; } else neg = 0; LOOP RET } else if (ex == 2) return x; else if (ey == 2) return y; else if (ex == 1 || ey == 0) { fn_00a79240(0x20000000); return NAN; } else return x;'
         .replace('LOOP',l).replace('XX',xx).replace('RET',rt).replace('T(&','%s(&'%t).replace('TY',ty).replace('UN',un).replace('LD',ld).replace('NAN',nn).replace('0.0)','0.0'+F+')'))
    G(a,D,'%s f(%s x, %s y)'%(ty,ty,ty),m,O)
# _FExp
O=[]
D=D0
co=dict(HU='43650000',LN='3fb8aa3b',C1='bf317216',C2='b3fbe8e8',P1='3c085413',Q0='3dccbf9e')
for nt,g,w,pr,rd in itertools.product(['x *= LN; short xc = (short)(x + (x < 0.0f ? -0.5f : 0.5f));','float g = x * LN; short xc = (short)(g + (g < 0.0f ? -0.5f : 0.5f));'],['g = xc; g = (float)((p[0] + g * C1) + g * C2);'],['const float z = g * g; const float w = Q0 * z;','float z = g * g; float w = z * Q0;'],['g *= z * P1 + 0.5f;','g = g * (z * P1 + 0.5f);','g = (P1 * z + 0.5f) * g;'],['(w + g + 1.0) / (w - g + 1.0) * y','((double)w + g + 1.0) / ((double)w - g + 1.0) * y','y * ((1.0 + (w + g)) / (1.0 + (w - g)))']):
    O.append('float x = p[0]; if (x < -HU || y == 0.0f) { p[0] = x < -HU ? 0.0f : y; return 0; } '.replace('p[0] = x < -HU ? 0.0f : y;','p[0] = 0.0f;' if 0 else 'p[0] = y;')+'else if (HU < x) { p[0] = inf_.f; return 1; } else { '+('float g; ' if 'float g' not in nt else '')+nt+' '+g+' if (-eps_.f < g && g < eps_.f) p[0] = y; else { '+w+' '+pr+' p[0] = '+rd+'; } return fn_00bcdd10s(p, xc + e); }')
D=D0+'extern "C" short fn_00bcdd10s(float*, int);\n'
X('00a792f0','short f(float* p, float y, short e)','_Z1fPffs',O,**co)
