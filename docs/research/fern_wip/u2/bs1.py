from rr3 import *
V=[];N=[]
H='struct Bs { int w[8]; int lo, hi; }; enum Er { E0, E3 = 3 }; inline int mx(int a, int b) { return a > b ? a : b; } inline const int& mxr(const int& a, const int& b) { return a < b ? b : a; }\n'
for op in ('|',):
 for lp in ('for (int i = 0; i < 7; i++) r->w[i + 1] = a->w[i + 1] OP (b->w[i + 1] << s) OP (b->w[i] >> (32 - s));','for (int i = 0; i < 7; i++) r->w[i + 1] = (b->w[i] >> (32 - s)) OP ((b->w[i + 1] << s) OP a->w[i + 1]);','for (int i = 1; i < 8; i++) r->w[i] = a->w[i] OP (b->w[i] << s) OP (b->w[i - 1] >> (32 - s));'):
  for f0 in ('r->w[0] = a->w[0] OP (b->w[0] << s);','r->w[0] = (b->w[0] << s) OP a->w[0];'):
   for hi in ('r->hi = b->hi >= a->hi ? b->hi : a->hi;','{ int h = b->hi; if (h < a->hi) h = a->hi; r->hi = h; }','r->hi = mx(b->hi, a->hi);','r->hi = mxr(a->hi, b->hi);'):
    for c in (0,1):
     G='int s = b->lo - a->lo; '+f0+' '+lp
     E='for (int i = 0; i < 8; i++) r->w[i] = a->w[i] OP b->w[i]; r->lo = a->lo; '
     if c==0: x='if (a->lo == b->lo) { %s%s } else if (a->lo > b->lo) { %s r->lo = b->lo; %s } else { %s r->lo = a->lo; %s }'%(E,hi,G,hi,G,hi)
     else: x='if (a->lo == b->lo) { %s } else if (a->lo > b->lo) { %s r->lo = b->lo; } else { %s r->lo = a->lo; } %s'%(E,G,G,hi)
     V.append((H+'Er f(Bs* r, const Bs* a, const Bs* b) { if (r == 0 || a == 0 || b == 0) return E3; '+x+' return E0; }').replace('OP',op)); N.append((lp[-20:],f0[-9:],hi[:14],c))
go2('00a2de14',V,None,'',2500)
