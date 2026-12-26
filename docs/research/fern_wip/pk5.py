import pk4
from pk4 import *
G=dict(F); F.clear()
a='00ad8d6c'
for x in list(dict.fromkeys(G[a])):
    y=x.replace('u32 t; int ty; volatile int er;','int t; int ty; volatile int er;').replace('\nvoid f(','\nstatic inline const char* na(const char* p) { return *p ? p : "N/A"; }\nstatic inline const char* nb(const Op* o) { const char* p = o->s; if (*p == 0) p = "N/A"; return p; }\nvoid f(').replace('u32 q = o->t','int q = o->t')
    add(a,[y.replace('*o->s ? o->s : "N/A"','na(o->s)'),y.replace('*o->s ? o->s : "N/A"','nb(o)')])
if __name__=='__main__': run(1500)
