import re,random,os
from pw1 import *
F.clear(); a='00ad5620'
s=re.sub(r'\n// as.*','',open('build/try/fx1_00ad5620.cpp').read())
i=s.index('void f(T* t) {'); j=s.index('while (*pp)'); print(s[i:j]); print(s[j:][:900])
ST=['int n = t->al->n;','u8* buf = (u8*)__builtin_alloca(n);','fn_00bc8580(buf, t->p, n);','s8 pri = -128;','s64 tm = t->a512 + t->a496;','Op** best = 0;','u32 cnt = 0;','s64 bd = 0;','Op* can = 0;','Op** const hd = &t->q;','Op** pp = hd;']
random.seed(3); seen=set(); L=[]
tl=s[j:].replace('t_r','t')
while len(L)<1500:
    o=ST[:]; 
    for _ in range(random.choice((1,2,3,5))):
        x=o.pop(random.randrange(len(o))); o.insert(random.randrange(len(o)+1),x)
    ix={x:k for k,x in enumerate(o)}
    if not(ix[ST[0]]<ix[ST[1]]<ix[ST[2]] and ix[ST[9]]<ix[ST[10]] and ix[ST[3]]<ix[ST[6]]): continue
    b=' '.join(o)
    if random.random()<.3: b=b.replace('Op** best = 0;','').replace('Op* can = 0;','Op* can = 0; Op** best = 0;' if random.random()<.5 else 'Op** best = 0; Op* can = 0;')
    if b in seen: continue
    seen.add(b); L.append(s[:i]+'void f(T* t) { '+b+' '+tl)
add(a,L); run(1500)
