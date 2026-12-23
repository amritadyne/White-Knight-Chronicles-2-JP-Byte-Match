import p6f; from p6f import *
PB=dict(C); C.clear()
base=PB['00d75d60'][1][1]
C['00d75d60']=[]
t2=base
i=t2.index('else { *d++ = s[i] + b; *d++ = s[i - 1] + b; }')
hd,tl=t2[:i],t2[i:]
for n_,(x,y) in {'p':('*d++ = b + s[i]; *d++ = s[i - 1] + b;',0),'q':('*d++ = s[i] + b; *d++ = b + s[i - 1];',0),'r':('*d++ = b + s[i]; *d++ = b + s[i - 1];',0)}.items():
  t=hd+tl.replace('*d++ = s[i] + b; *d++ = s[i - 1] + b;',x)
  for m,(g,h) in {'w':('fn_00bc8580(d, s, n * 4)','cp(d, s, n * 4)'),'k':('fn_00bc8580(d, s, n * 4)','cp(d, s, n)')}.items():
    C['00d75d60'].append((n_+m,t.replace(g,h).replace('enum Ty','static inline void cp(%s) { fn_00bc8580(d, s, n%s); }\nenum Ty'%(('void* d, const void* s, int n','') if m=='w' else ('int* d, const int* s, int n',' * 4')))))
s=PB['00e03ef8'][1][1]
C['00e03ef8']=[('a',s.replace('a[i] == c','c == a[i]')),('b',s.replace('Hk<Cn*>& a = w->c; for (int i = a.n - 1;','Cn* x = c; Hk<Cn*>& a = w->c; for (int i = a.n - 1;').replace('a[i] == c','a[i] == x')),('c',s.replace('for (int i = a.n - 1; i >= 0; i--)','int n = a.n; for (int i = n - 1; i >= 0; i--)')),('e',s.replace('Hk<Cn*>& a = w->c; for (int i','Hk<Cn*>& a = w->c; int i; for (i')),('f',s.replace('Wd* w, Cn* c)\n','').replace('void @','').replace('if (c->k == 0) return; ','if (c->k != 0) { ').replace('fire(w, c, false); }','fire(w, c, false); } }'))]
s=PB['00e2df98'][0][1]
o='{ Lk* x = q->a; q->a = q->b; q->b = x; }'
s=s.replace(o,'sp(q->a, q->b);').replace('if (t->n > 1) qs(t->d, 0, t->n - 1);','srt(t->d, t->n);').replace('extern "C" void fn_00e2df98','static inline void srt(En* p, int n) { if (n > 1) qs(p, 0, n - 1); }\nstatic inline void sp(Lk*& a, Lk*& b) { Lk* t = a; a = b; b = t; }\nextern "C" void fn_00e2df98')
C['00e2df98']=[('a',s),('b',s.replace('q->b->b()->p > q->a->b()->p','q->a->b()->p < q->b->b()->p')),('c',s.replace('En* b = t->d; En* e = b + t->n; for (En* q = b; q < e; q++)','for (En* q = t->d, *e = t->d + t->n; q < e; q++)')),('d',s.replace('if (q->b->b()->p > q->a->b()->p)','int pb = q->b->b()->p; int pa = q->a->b()->p; if (pa < pb)')),('e',s.replace('if (q->b->b()->p > q->a->b()->p)','Bd* y = q->b->b(); Bd* x = q->a->b(); if (x->p > y->p)'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
