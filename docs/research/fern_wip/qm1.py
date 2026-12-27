import re,sys
from pk8 import desc
from pw1 import S
from itertools import permutations,product
a='00ad3880'; s=re.sub(r'\n// as.*','',open(S+'/keep/vt_00ad3880.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
s=re.sub(r'(V& operator=\(const V& o\) \{)[^}]*\}',r'\1 @P return *this; }',s); s=re.sub(r'struct V \{ void\* a; u32 b; u32 c; u64 d; void\* e;','struct V { @T',s)
i=s.index('static inline Op* fail'); b=s.rindex('Op* f(T* t')
s=s[:i]+'struct Op_tw : Op {};\nstatic inline Op* fail(T* t, Op* o, Op* q, int e) { q->er = e; return fn_00ad20bc(t, o); }\n'+s[s.index('\n',i)+1:b]
s+='''Op* f(T* t, At* at, const char* path, void* d, s64 a, s64 b) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; Op_tw* o2 = (Op_tw*)o; @B if (@1) return fail(t, @F, 0x80010707); if (@2) return fail(t, @F, 0x80010707); if (@3) return fail(t, @F, 0x80010707); return fn_00ad2178(t, @R); }'''
b0='o->a144 = d; o->a192 = d; o->ty = 11; o->a128 = b; o->a168 = b; o->a184 = o->a112 = a; o->st = 1; sn(&o->nm, path); o->v = nv;'
B=[b0]
S0=['sn(&%s->nm, path);','%s->v = nv;']
for x,y in product(('o','o2'),repeat=2):
  for st in ('o->st = 1; sn(&%s->nm, path); %s->v = nv;','sn(&%s->nm, path); o->st = 1; %s->v = nv;','sn(&%s->nm, path); %s->v = nv; o->st = 1;'):
    for h in ('o->a144 = d; o->a192 = d; o->ty = 11; o->a128 = b; o->a168 = b; o->a184 = o->a112 = a; ','o->ty = 11; o->a144 = d; o->a192 = d; o->a128 = b; o->a168 = b; o->a112 = a; o->a184 = a; ','o->a144 = d; o->a192 = d; o->a128 = b; o->a168 = b; o->a112 = a; o->a184 = a; o->ty = 11; '):
      B.append(h+st%(x,y))
      B.append(h.replace('o->','o2->')+st%(x,y))
P=[' '.join('%s = o.%s;'%(x,x) for x in p) for p in permutations('abcde')]
o=dict(P=['a = o.a; d = o.d; b = o.b; c = o.c; e = o.e;']+P,B=B,F=['o, o','o, o2','o2, o2','o2, o'],R=['o','o2'],
 T=['void* a; u32 b; u32 c; u64 d; void* e;']+[' '.join(t) for t in product(['void* a;','u32 a;'],['void* b;','u32 b;','int b;'],['void* c;','u32 c;','int c;'],['u64 d;'],['void* e;','u32 e;','int e;'])])
o['1']=['unlikely(b < 0)','b < 0']; o['2']=['unlikely(a < 0)','a < 0']; o['3']=['badat(at, 0x3000)','at && unlikely((at->fl & 0x3000) != 0)','at && (at->fl & 0x3000)']
def g(c):
    x=s
    for k in o: x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__': desc(a,o,g,80)
