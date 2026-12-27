exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
for a in ('00b5eb54','00b5ed70'):
 s=open(S+'/tym/p2_%s.cpp'%a).read(); V=[]
 m=re.search(r'const char\* s = n->a56\(\);.*?(o->n\d+\+\+;)',s)
 for R in ('u32 p; u32 q;','void* p; void* q;','void* p; u32 q;'):
  for T_ in ('u32 a; void* b; u32 c;','u32 a; void* b; void* c;','void* a; void* b; void* c;','const char* a; u32 b; u32 c;'):
   z=re.sub(r'struct R3 \{ (\w+) a;[^}]*\}',r'struct R3 { \1 a; %s }'%R,s); z=re.sub(r'struct Tt \{[^}]*\}','struct Tt { %s }'%T_,z)
   z=re.sub(r'inline void add\(.*?\); inline void add\(.*?\);','',z); z=re.sub(r'(?m)^inline void Qq::add.*\n','',z)
   z=z.replace('static inline void g(','static inline void ad(Qq* o, const char* s, u32 k, u32 v) { Tt* t = (Tt*)o->al(12); t->a = (__typeof__(t->a))fn_00b63da8(s); t->b = (__typeof__(t->b))k; t->c = (__typeof__(t->c))v; CNT }\nstatic inline void g(')
   for w in ('fn_00b5c894(o, n, &r); ad(o, s, (u32)r.p, (u32)r.q);','fn_00b5c894(o, n, &r); R3 w = r; ad(o, s, (u32)w.p, (u32)w.q);','fn_00b5c894(o, n, &r); u32 k = (u32)r.p; u32 v = (u32)r.q; ad(o, s, k, v);'):
    for cn in (0,1):
      y=z.replace('CNT',m[1] if cn else ''); mm=re.search(r'const char\* s = n->a56\(\);.*?(o->n\d+\+\+;)',y[y.index('static inline void g('):])[0]
      V.append(y.replace(mm,'const char* s = n->a56(); R3 r; '+w+('' if cn else ' '+m[1])))
 go(a,V,'u2_%s.cpp'%a)
s=open(S+'/tym/p2_00b89f90.cpp').read().replace('lo = 0; hi','lo = 0; hi').replace('b->lo = base;','b->lo = (void*)base;'); V=[]
t='h->w4 = x; b->lo = (void*)base; h->cur = b; h->cur->hi = size + base; h->first = b;'; assert t in s
P=['h->w4 = x;','b->lo = (void*)base;','h->cur = b;','h->cur->hi = size + base;','h->first = b;']
for p in itertools.permutations(P): V+= [s.replace(t,' '.join(p)),s.replace(t,' '.join(p).replace('h->cur->hi','b->hi')),s.replace(t,' '.join(p).replace('h->cur = b;','h->cur = h->first;'))]
V+=[s.replace(t,x) for x in ('h->w4 = x; b->lo = (void*)base; h->cur = h->first = b; b->hi = size + base;','h->w4 = x; b->lo = (void*)base; h->first = h->cur = b; b->hi = size + base;','h->w4 = x; h->first = h->cur = b; h->cur->lo = (void*)base; h->cur->hi = size + base;','h->w4 = x; h->first = h->cur = b; h->first->lo = (void*)base; h->first->hi = size + base;')]
go('00b89f90',V,'u2_00b89f90.cpp')
