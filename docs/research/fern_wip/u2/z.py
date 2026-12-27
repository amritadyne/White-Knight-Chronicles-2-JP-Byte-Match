import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
D=D0+'static const u16 mk_[16] = { '+', '.join(hex((1<<k)-1) for k in range(16))+' };\nstatic const u32 sb_[2] = { 1, 0 };\n'
O=[]
N='(p[0] & 0x7f) != 0 || p[1] != 0'
Z=['if ((p[0] & ~0x8000) == 0 && p[1] == 0) Q0; ELSE { BODY }','if ((p[0] & ~0x8000) != 0 || p[1] != 0) { BODY } ELSE Q0;']
B=['e = -e - n + 150; if (e <= 0) Q0; ELSE if (23 < e) { p[0] &= 0x8000; p[1] = 0; QM; } ELSE { f1 = mk_[e & 15]; e >>= 4; u16* q = &p[sb_[e]]; f1 &= *q; *q ^= f1; if (0 < e) { f1 |= p[1]; p[1] = 0; } Q(f1 != 0 ? -1 : 0); }']
F=['Q(%s ? 2 : 1);'%N,'if (%s) Q2; ELSE Q1;'%N,'if ((p[0] & 0x7f) == 0 && p[1] == 0) Q1; ELSE Q2;','Q((short)(%s ? 2 : 1));'%N]
W=['if (e == 255) { F } ELSE { Z }','if (e != 255) { Z } ELSE { F }','if (((p[0] & 0x7f80) >> 7) == 255) { F } ELSE { e = (p[0] & 0x7f80) >> 7; Z }','if ((p[0] & 0x7f80) == 0x7f80) { F } ELSE { Z }','switch (e) { case 255: F break; default: Z }','if (e < 255) { Z } ELSE { F }']
for w,z,f,ret,et in itertools.product(W,Z,F,[0,1,2],['short','int']):
    s=w.replace('Z',z).replace('BODY',B[0]).replace('F',f)
    if ret==1:
        s=s.replace('Q0','r = 0').replace('QM','r = -1').replace('Q1','r = 1').replace('Q2','r = 2').replace('Q(','r = (').replace('ELSE','else'); s='short r; '+s+' return r;'
    else:
        s=s.replace('Q0','return 0').replace('QM','return -1').replace('Q1','return 1').replace('Q2','return 2').replace('Q(','return (').replace('ELSE','else' if ret==0 else '')
    O.append('u16* p = (u16*)px; u16 f1; %s e = (p[0] & 0x7f80) >> 7; '%et+s)
0 and G('00a790c0',D,'short f(float* px, short n)','_Z1fPfs',O)
for a,ty,t,un,ld,m,nn in (('00a77e0c','double','fn_00a78f80','fn_00bcdce0','fn_00bcdcf0','_Z1fdd','nand_'),('00a78040','float','fn_00a791d4','fn_00bcdd00','fn_00bcdd10','_Z1fff','nanf_')):
    D=D0+'extern "C" { short fn_00bcdce0(short*, double*); short fn_00bcdcf0(double*, int); } union Uw { double d; float f; u16 w[4]; }; static inline short un_(short* e, %s* w) { return %s(e, w); }\nstatic inline void ld_(%s* w, int n) { %s(w, n); }\nextern const double nand_; extern const float nanf_;\n'%(ty,un,ty,ld)
    O=[]
    F='f' if ty=='float' else ''
    IN='for (; 0 <= n; --n) { w = y; LD(&w, n); if (w <= x) { x -= w; break; } } '
    L=['w = y; UN(&yc, &w); w = x; for (n = 0; 0 <= n && UN(&xc, &w) != 0 && 0 <= (n = xc - yc); w = x) '+IN,
       'w = y; UN(&yc, &w); n = 0; w = x; while (0 <= n && UN(&xc, &w) != 0 && 0 <= (n = xc - yc)) { '+IN+' w = x; }',
       'w = y; UN(&yc, &w); w = x; for (n = 0; 0 <= n && UN(&xc, &w) != 0; w = x) { n = xc - yc; if (n < 0) break; '+IN+'}',
       'w = y; UN(&yc, &w); n = 0; for (;;) { if (n < 0) break; w = x; if (UN(&xc, &w) == 0) break; if ((n = xc - yc) < 0) break; '+IN+'}']
    for l,rt,u,l2,k in itertools.product(L,['return neg ? -x : x;',ty+' r = x; if (neg) r = -x; return r;','if (neg) return -x; else return x;'],[un,'un_'],[ld,'ld_'],[0,1]):
        O.append((ty+' w; short yc, xc; ' if k==0 else 'short yc, xc; '+ty+' w; ')+'short ex = T(&x); short ey = T(&y); if (ex < 0 && ey < 0) { short n, neg; if (y < 0.0) y = -y; if (x < 0.0) { x = -x; neg = 1; } else neg = 0; LOOP RET } else if (ex == 2) return x; else if (ey == 2) return y; else if (ex == 1 || ey == 0) { fn_00a79240(0x20000000); return NAN; } else return x;'
         .replace('LOOP',l).replace('RET',rt).replace('T(&','%s(&'%t).replace('TY',ty).replace('UN',u).replace('LD',l2).replace('NAN',nn).replace('0.0)','0.0'+F+')'))
    G(a,D,'%s f(%s x, %s y)'%(ty,ty,ty),m,O)
