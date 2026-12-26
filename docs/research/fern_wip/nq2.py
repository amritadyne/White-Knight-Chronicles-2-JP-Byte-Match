import nq1,random; from nq1 import *
F.clear(); random.seed(7)
base={'mx':'t->mx = mx;','s':'t->s = s;','cv':'t->cv = cv;','st':'t->st = 0;','n':'t->n = n;','a':'t->w72 = 0;','eq':'t->eq = eq;','b':'t->w76 = 0;','port':'t->port = port;','f':'t->f0 = x0; t->f1 = x1; t->f2 = x2;','c':'t->w80 = 0;'}
OR=['mx cv s eq port f n st a b c','st a b c mx cv s eq port f n','mx cv eq port s n f st a b c','s n mx cv eq port f st a b c','st a b c s n mx cv eq port f','mx cv eq s port n st a b c f','mx cv st a b c eq port s n f','st a b mx cv s n eq port f c','s mx cv st n a eq b port f c','mx s cv st n a eq b port f c','st a b c f mx cv s eq port n','mx cv s st a b c n eq port f','st a b c mx cv eq port s n f','n s st a b c mx cv eq port f','mx cv eq port f s n st a b c','f mx cv eq port s n st a b c']
VS=[('p',V2[0].replace(')t;',')p;')),('p',V2[1].replace(')t;',')p;')),('p','*(volatile struct Vz*)p = zz; ')]
for ch in ('a','p'):
 for vs in (0,1):
  for o in OR:
    k=random.choice([0,1]) if ch=='p' else 0
    l=LL[0].replace('IT','u32').replace('LAST','((u64)(u32)p->d & ~7ULL) | 3')
    tail='p->a = 0; p->b = 0; for (int i = 0; i < 31; i++) p->h[i] = -1; '
    if ch=='a':
        pre='static inline void li(R* p, u32 c) { %s }\n'%(l+V2[1].replace(')t;',')p;')+tail)
        call='li(t, n + 1); '
    else:
        pre='static inline void li2(volatile R* p) { %s }\nstatic inline void li(R* p, u32 c) { %s li2(p); }\n'%(V2[k].replace(')t;',')p;')+tail,l); call='li(t, n + 1); '
    C('00b76218','P1RjP2Sp',hv(1,1,vs)+pre+'int f(R* t, u32 n, Sp* s) { %s%s%s%s return 0; }'%(CK,SY3,call,' '.join(base[x] for x in o.split())))
if __name__=='__main__': print(len(F['00b76218'])); r=par('00b76218',F['00b76218'],120); print([(x[0],int(x[2][-7:-4])-900) for x in r[:20]])
