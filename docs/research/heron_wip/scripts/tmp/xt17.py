exec(open('/tmp/claude-0/xt14.py').read().split("best([('swap'")[0])
i=s.index('E2* q = &e->q; u32 id'); j=s.index('if (x &&',i); 
e=s.index('e = fn_000f3bdc(u, id);',j)
Q=['E2* q = &e->q; ','E2* q = &e->q; void* v = q; ','char* q0 = (char*)e + 12; E2* q = (E2*)q0; ']
L=[]
mid=s[j:e]
hd='static inline X* gx(K* k, E2* q) { return fn_003f4904(k, q->k28); } static inline X* gb(K* k, E2* q, u8* b) { *b = 0; return fn_003f4904(k, q->k28); } static inline u8 ch(K* k, E2* q) { u8 b = 0; X* x = fn_003f4904(k, q->k28); if (x && x->f31()) fn_0013e294(q, &b); return b; } static inline bool ch2(K* k, E2* q) { u8 b = 0; X* x = fn_003f4904(k, q->k28); if (x && x->f31()) { fn_0013e294(q, &b); if (b) return true; } return false; } static inline void ch3(U* u, K* k, E* e) { u8 b = 0; E2* q = &e->q; X* x = fn_003f4904(k, q->k28); if (x && x->f31()) { fn_0013e294(q, &b); if (b) fn_000f55dc(u, e->k4); } }\nstruct S { char p0'
def add(n,x,m=None): L.append((n,(s[:i]+x+(mid if m is None else m)+s[e:]).replace('struct S { char p0',hd,1)))
for q in ('E2* q = &e->q; u32 id = e->k4; ','u32 id = e->k4; E2* q = &e->q; '):
    add('gx',q+'b = 0; X* x = gx(k, q); '); add('gb',q+'X* x = gb(k, q, &b); ')
    add('ch',q+'if (ch(k, q)) fn_000f55dc(u, e->k4); ',''); add('ch2',q+'if (ch2(k, q)) fn_000f55dc(u, e->k4); ','')
    add('u8',q+'u8 b = 0; X* x = fn_003f4904(k, q->k28); '); add('ub',q+'bool b = false; X* x = gx(k, q); ')
    add('u8n',q+'int n = q->k28; u8 b = 0; X* x = fn_003f4904(k, n); ')
add('ch3','u32 id = e->k4; ch3(u, k, e); ','')
best(L)
b0='b = 0; X* x = fn_003f4904(k, q->k28);'
for y in ('int','s64','u32'):
  L=[(y,s.replace('X* fn_003f4904(K*, int)','X* fn_003f4904(K*, %s)'%y)),(y+'v',s.replace('X* fn_003f4904(K*, int)','X* fn_003f4904(void*, %s)'%y))]
  best(L)
open('build/heron/uk/0010f794.cpp','w').write(s)
