import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/r.py').read().split("# roundf")[0])
D0=D
for t in ('u16','s16','int','bool','u32'):
    D0+='static inline %s ga_%s(float x) { Fv v; v.f = x; return v.w[0] & 0x8000; }\nstatic inline %s gb_%s(const float& x) { return ((const u16*)&x)[0] & 0x8000; }\nstatic inline %s gc_%s(const float* x) { return ((const Fv*)x)->w[0] & 0x8000; }\n'%((t,)*6)
D=D0
O=[]
T=[a+b for a in ('ga_','gc_') for b in ('u16','s16','int','bool','u32')]
def c(g,v): return '%s(%s%s)'%(g,'&' if g[:3]=='gc_' else '',v)
for s,ot,op,it in itertools.product(T,['z = ex == ey ? 1.0f : 0.0f;'],['i = S1 ? 8 : 0; if (S2) i ^= 6;','i = S1 ? 8 : 0; if (S2) i |= 6;','i = S1 ? 8 : 0; i |= S2 ? 6 : 0;'],['u32','u16']):
    O.append(it+' i; float z; short ex = fn_00a791d4(&x); short ey = fn_00a791d4(&y); if (ex <= 0 && ey <= 0) { i = 0; if (S1) { y = -y; i = 8; } if (S2) { x = -x; i ^= 6; } if (x < y) { i ^= 2; z = x / y; } else z = ex == 0 ? 0.0f : y / x; } else if (ey == 2) return y; else if (ex == 2) return x; else { '.replace('S1','ga_int(y)').replace('S2','ga_int(x)')+ot+' '+op.replace('S1',c(s,'y')).replace('S2',c(s,'x'))+' if (ey == 1) i ^= 2; } return fn_00a79020(z, i);')
G('00a778a0',D,'float f(float y, float x)','_Z1fff',O)
# atanf-like acos: x itself reused
O=[]
D=D0+'static inline float rt(float x) { float r; __asm__ ("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }\n'
for ty,l,p in itertools.product(['u32','int','u16'],['1.0f + x','x + 1.0f'],['(1.0f - x) * x + (1.0f - x)','(1.0f - x) + x * (1.0f - x)']):
    O.append(D+'float f(float x) { '+re.sub(r'\bRT\b',fl('3f3504f3'),'TY i; if (x != x) return x; if (x < 0.0f) { x = -x; i = 4; } else i = 2; if (x <= RT) x = fn_00a79020(x / rt((1.0f - x) * (LL)), i & 6); else if (x <= 1.0f) x = fn_00a79020(rt(PP) / x, (i ^ 2) & 6); else { fn_00a79240(0x20000000); x = nan_.f; } return x;'.replace('LL',l).replace('PP',p).replace('TY',ty))+' }\n// as ._Z1ff 00a77688\n')
go('00a77688',O)
# fmod
for a,ty,t,un,ld,m,nn in (('00a77e0c','double','fn_00a78f80','fn_00bcdce0','fn_00bcdcf0','_Z1fdd','nand_'),('00a78040','float','fn_00a791d4','fn_00bcdd00','fn_00bcdd10','_Z1fff','nanf_')):
    D=D0+'extern "C" { short fn_00bcdce0(short*, double*); void fn_00bcdcf0(double*, int); } extern const double nand_; extern const float nanf_;\n'
    O=[]
    F='f' if ty=='float' else ''
    for n,nt in itertools.product(['n >= 0 && LL','LL'],['short','int']):
      for lt in ('short xc, yc;','short yc, xc;'):
       for w in ('for (n = xc - yc; n >= 0; --n)',):
        O.append('short ex = T(&x); short ey = T(&y); if (ex < 0 && ey < 0) { short neg; if (y < 0.0) y = -y; if (x < 0.0) { x = -x; neg = 1; } else neg = 0; { TY w; CHARS w = y; UN(&yc, &w); for (;;) { w = x; if (UN(&xc, &w) == 0) break; short n = xc - yc; if (n < 0) break; NT i = 0; for (; ; ) { w = y; LD(&w, xn - i); if (w <= x) { x -= w; break; } i++; if (--n == -1) break; } if (n <= 0) break; } } return neg ? -x : x; } else if (ex == 2) return x; else if (ey == 2) return y; else if (ex == 1 || ey == 0) { fn_00a79240(0x20000000); return NAN; } else return x;'
         .replace('short n = xc - yc;','short n = xc - yc; const short xn = n;').replace('CHARS',lt).replace('NT i',nt+' i').replace('T(&','%s(&'%t).replace('TY',ty).replace('UN',un).replace('LD',ld).replace('NAN',nn).replace('0.0)','0.0'+F+')'))
    G(a,D,'%s f(%s x, %s y)'%(ty,ty,ty),m,O)
# _FDint
O=[]
D=D0+'extern const u16 mk_[16]; extern const struct { u16 m[16]; int sub[2]; } tb_;\n'
for tb in ('tb_.m[xchar & 15]','mk_[xchar & 15]'):
  sb='tb_.sub[xchar >> 4]' if tb[0]=='t' else '((const int*)(mk_ + 16))[xchar >> 4]'
  for v in range(3):
    O.append('short xchar = (p[0] & 0x7f80) >> 7; if (xchar == 255) return (p[0] & 0x7f) != 0 || p[1] != 0 ? 2 : 1; else if ((p[0] & ~0x8000) == 0 && p[1] == 0) return 0; '+['','xchar = 150 - xchar - n;','xchar = 0x96 - (xchar + n);'][v]+['xchar = -xchar - n + 150;','',''][v]+' if (xchar <= 0) return 0; else if (23 < xchar) { p[0] &= 0x8000; p[1] = 0; return -1; } else { u16 frac = TB; p[SB] &= frac; '.replace('p[SB] &= frac;','u16* q = &p[SB]; frac &= *q; *q ^= frac;').replace('TB',tb).replace('SB',sb)+' switch (xchar >> 4) { case 1: frac |= p[1]; p[1] = 0; } return frac != 0 ? -1 : 0; }')
G('00a790c0',D,'short f(u16* p, int n)','_Z1fPti',O)
