import random
random.seed(7); R=random.choice
s=open('build/try/zj/00bf5754_504.cpp').read()
a=s.index('    void insert_index('); b=s.index('\n',a)+1
fi=s.index('    static u32 find('); fj=s.index('\n    }\n',fi)+7; F=s[fi:fj]
print(F)
def gen():
    f=F
    f=f.replace('        u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;\n',R(['        u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;\n','        u32 lo = 0, hi = count - 1;\n        int mid = 0;\n','        int mid = 0;\n        u32 lo = 0;\n        u32 hi = count - 1;\n','        int lo = 0; u32 hi = count - 1;\n        int mid = 0;\n','        u32 mid = 0; u32 lo = 0; u32 hi = count - 1;\n']))
    m='mid = lo + ((hi - lo) >> 1);'; assert m in f
    f=f.replace(m,R([m,'mid = lo + (hi - lo) / 2;','mid = (hi - lo) / 2 + lo;','{ u32 half = (hi - lo) >> 1; mid = lo + half; }','{ u32 half = (hi - lo) >> 1; mid = half + lo; }','mid = (int)lo + (int)((hi - lo) >> 1);','mid = hi - lo; mid = lo + ((u32)mid >> 1);','mid = middle(lo, hi);']))
    f='    static u32 middle(u32 a, u32 b) { return a + (b - a) / 2; }\n'+f
    ct=R(('u32','u16','u16','int'))
    A=[f'{ct} count = used.count;','u16* t = indices();']
    if R((0,1)): A.append('u32 key = e->key;'); K='key'
    else: K='e->key'
    if R((0,1)): A.append('cache_entry* base = block->base;'); BB='base'
    else: BB='block->base'
    random.shuffle(A)
    c=f'u32 pos = upper(count, {K}, t, {BB});'
    ps=['u16* t','u32 count','u32 pos','cache_entry* e']; pt=R(('u32','u32','u16','const u32&','int')); ps[2]=pt+' pos'; ps[1]=R(('u32','u32','u16','const u32&','int'))+' count'
    ar=['t','count','pos','e']; o=[0,1,2,3]; random.shuffle(o)
    N2='count'
    body=f't += pos; fn_00bc2ef0(t + 1, t, (count - pos) * 2); *t = index(e); for (u16 i = pos; i <= count; i++, t++) {{ cache_entry* x = entry(*t); if (x != 0) x->at = i; }}'
    mode=R((0,1,2,3))
    par=', '.join(ps[q] for q in o); call=', '.join(ar[q] for q in o)
    if mode==0: h=f'    void put({par}) {{ if (pos <= count) {{ {body} }} }}\n'; w=f'put({call});'
    elif mode==1: h=f'    void put({par}) {{ if (pos > count) return; {body} }}\n'; w=f'put({call});'
    elif mode==2: h=f'    void put({par}) {{ {body} }}\n'; w=f'if (pos <= count) put({call});'
    else: 
        p1='u32 pos, u32 count' if R((0,1)) else 'u32 count, u32 pos'
        h=f'    static bool fits({p1}) {{ return pos <= count; }}\n'; w=f'if (fits({"pos, count" if p1.startswith("u32 pos") else "count, pos"})) {{ {body} }}'
    ins=h+f'    void insert_index(cache_entry* e) {{ {" ".join(A)} {c} {w} }}\n'
    return s[:fi]+f+s[fj:a]+ins+s[b:]
seen=set();n=0
while n<1300:
    t=gen()
    if t in seen: continue
    seen.add(t); open(f'build/try/zk/00bf5754_{n}.cpp','w').write(t); n+=1
