import pl7
from pl7 import *
L45=opt['L'][0]
o2['O']+=['if (off == -1) { off = h->pos; const s64 e = n + off; h->pos = mn(h->sz, e); }','if (off == -1) { off = h->pos; h->pos = off + n < h->sz ? off + n : h->sz; }','if (off == -1) { s64 q = h->pos; h->pos = mn(h->sz, q + n); off = q; }','if (off == -1) { off = h->pos; h->pos = mn(h->sz, n + h->pos); }','if (off == -1) { off = h->pos; h->pos += n; if (h->pos > h->sz) h->pos = h->sz; }','if (off < 0) { off = h->pos; h->pos = mn(h->sz, off + n); }','if (unlikely(off == -1)) { off = h->pos; h->pos = mn(h->sz, off + n); }','if (off == -1) { off = h->pos; h->pos = mn(h->sz, n + off); }']
Y0,Y1=o2['Y']
o2['Y']+=[Y0.replace('off < -1','off <= -2'),Y0.replace('off < -1','-1 > off'),Y0.replace('off < -1','off + 1 < 0'),Y0.replace('off < -1','!(off >= -1)'),Y0.replace('if (unlikely(off < -1)) return','bool bo = off < -1; if (unlikely(bo)) return')]
o2['A']+=['o->a144 = d; o->a192 = d; o->a128 = n; o->a168 = n; o->a184 = o->a112 = off;','o->a144 = d; o->a192 = d; o->a128 = n; o->a168 = n; o->a112 = o->a184 = off;']
if __name__=='__main__': 
    s0=gen2({k:v[0] for k,v in o2.items()}); print(s0[-1100:])
    desc(a2,o2,gen2,90)
