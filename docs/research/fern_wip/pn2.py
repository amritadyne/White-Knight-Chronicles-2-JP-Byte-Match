import pn1
from pn1 import *
pn1.h=pn1.h.replace('N* volatile hd;','N* hd;').replace('N* n = q->hd; q->hd = 0;','@H').replace('static inline bool wk','struct Hd { N* n; N* tk() { N* r = n; n = 0; return r; } };\nstatic inline N* xp(N** p) { N* o = *p; *p = 0; return o; }\nstatic inline N* xv(N* volatile* p) { N* o = *p; *p = 0; return o; }\nstatic inline N* xw(N** p) { N* o = *p; if (o) ; *p = 0; return o; }\nstatic inline bool wk')
o5['H']=['N* n = xp(&q->hd);','N* n = ((Hd*)&q->hd)->tk();','N* n = xv(&q->hd);','N** p = &q->hd; N* n = *p; *p = 0;','N* volatile* p = &q->hd; N* n = *p; *p = 0;','N* volatile& p = q->hd; N* n = p; p = 0;','N* n = q->hd; q->hd = 0;','N* n = (N*)xc((volatile u32*)&q->hd, 0);']
if __name__=='__main__': desc(a,o5,g5,80)
