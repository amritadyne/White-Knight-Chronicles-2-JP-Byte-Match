import os
p=os.environ['S']+'/mr9.py'; s=open(p).read()
s=s.replace('g->n = 0; g->l = 0;','g->l = 0; g->n = 0;').replace('s->p = 0; s->h = 0;','s->h = 0; s->p = 0;')
s=s.replace('q->p = fn_0105ad88(k); *q->p = q->c;','*(q->p = fn_0105ad88(k)) = q->c;').replace('q->n = 0; q->m = 0;','q->m = 0; q->n = 0;',1)
s=s.replace('t->a[h[0] + 128] = 1; t->a[h[0] + 144] = 0;','((Z*)((char*)t + (h[0] * 4 + 512)))->f = 1; ((Z*)((char*)t + (h[0] * 4 + 576)))->f = 0;').replace("W='struct Cb {","W='struct Z { char x[80]; int f; };\\nstruct Cb {")
open(p,'w').write(s)
