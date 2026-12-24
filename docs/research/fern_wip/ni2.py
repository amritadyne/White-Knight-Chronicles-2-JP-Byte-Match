import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
P=[]
TX='struct Tx { u8 fmt, mip, dim, cube; u32 remap; u16 w, h, d; u8 loc, pad; u32 pitch, off; };\n'
f1=['((t->loc) + 1) | ((t->cube) << 2) | 8 | ((t->dim) << 4) | ((t->fmt) << 8) | ((t->mip) << 16)','(t->loc + 1) | (t->cube << 2) | (t->dim << 4) | (t->fmt << 8) | (t->mip << 16) | 8','(t->mip << 16) | (t->fmt << 8) | (t->dim << 4) | 8 | (t->cube << 2) | (t->loc + 1)','((t->loc + 1) | (t->cube << 2) | 8 | (t->dim << 4)) | (t->fmt << 8) | (t->mip << 16)','8 | (t->loc + 1) | (t->cube << 2) | (t->dim << 4) | (t->fmt << 8) | (t->mip << 16)']
r1=['(t->h) | ((t->w) << 16)','((t->w) << 16) | (t->h)']
p1=['(t->pitch) | ((t->d) << 20)','((t->d) << 20) | (t->pitch)']
CK='if (c->cur + 9 > c->end) { if (c->cb(c, 9) != 0) return; }'
WR='u32* q = c->cur; q[0] = (2 << 18) | (0x1a00 + i * 32); q[1] = @o; q[2] = @f; CUR+= 3; q = c->cur; q[0] = (1 << 18) | (0x1a18 + i * 32); q[1] = @r; CUR+= 2; q = c->cur; q[0] = (1 << 18) | (0x1840 + i * 4); q[1] = @p; CUR+= 2; q = c->cur; q[0] = (1 << 18) | (0x1a10 + i * 32); q[1] = @m; CUR+= 2;'.replace('CUR','c->cur ')
for f_ in f1:
 for r_ in r1:
  for p_ in p1:
   ex={'o':'t->off','f':f_,'r':r_,'p':p_,'m':'t->remap'}
   for loc in ('','ofrpm','frp','ofmrp','f','mo','omfrp','om','rpfom'):
    for pos in (0,1):
     if not loc and pos: continue
     ls=' '.join('const u32 v_%s = %s;'%(k,ex[k]) for k in loc)
     w=WR
     for k in 'ofrpm': w=w.replace('@'+k,'v_'+k if k in loc else '('+ex[k]+')')
     for ns in ('const u8 i','u32 i'):
      for call in ('ST(G_.p->c, G_.i, G_.t);','go'):
       cl='const Tx* t = G_.t->t; if (t) ST(G_.p->c, G_.i, t);' if call=='go' else 'if (G_.t->t) ST(G_.p->c, G_.i, G_.t->t);'
       P.append(SA+CT+TX+'struct T { u32 z[19]; Tx* t; }; struct P3 { u32 z[5]; Ct* c; }; struct Gs { u32 z[2]; u32 i; T* t; P3* p; }; extern Gs G_ __asm__("lbl_G");\nstatic inline void ST(Ct* c, %s, const Tx* t) { %s %s %s }\nvoid f() { %s }'%(ns,ls if pos==0 else CK,CK if pos==0 else ls,w,cl))
C('00b82aa4','v',*P)
if __name__=='__main__': main()
