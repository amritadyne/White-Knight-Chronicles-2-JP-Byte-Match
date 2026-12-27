import re,os,bat,itertools
S=os.environ['S']
for a in ('00a3f8d0','00a3fa6c'):
    s=open(S+'/keep/hj_%s.cpp'%a).read(); V=[]
    i=s.index('b.m_0[0].a'); j=s.index('stub_00a2d648(o'); fi=re.search(r'(?m)^\w[^\n]* f\(',s).start()
    H1='static inline void ad(Bf* b, u32 p, u32 n) { b->m_0[b->m_68].a = p; b->m_0[b->m_68].b = n; b->m_64 += n; b->m_68++; }\n'
    H2='static inline void ad(Bf* b, u32 p, u32 n) { int i = b->m_68; b->m_0[i].a = p; b->m_0[i].b = n; b->m_68 = i + 1; b->m_64 += n; }\n'
    H3='static inline void ad(Bf* b, u32 p, u32 n) { b->m_0[b->m_68].a = p; b->m_0[b->m_68].b = n; b->m_68++; b->m_64 += n; }\n'
    B=['b.m_64 = 0; b.m_68 = 0; ad(&b, o->m_28, o->m_24); ad(&b, (u32)bf, n); ad(&b, (u32)hd, 4); ',
       'b.m_68 = 0; b.m_64 = 0; ad(&b, o->m_28, o->m_24); ad(&b, (u32)bf, n); ad(&b, (u32)hd, 4); ',
       'b.m_0[0].a = o->m_28; b.m_0[0].b = o->m_24; b.m_64 = o->m_24; b.m_68 = 1; ad(&b, (u32)bf, n); ad(&b, (u32)hd, 4); ',
       'b.m_0[0].a = o->m_28; b.m_0[0].b = o->m_24; b.m_0[1].a = (u32)bf; b.m_0[1].b = n; b.m_0[2].a = (u32)hd; b.m_0[2].b = 4; int l = o->m_24 + n; b.m_64 = l + 4; b.m_68 = 3; ',
       'b.m_0[0].a = o->m_28; b.m_0[0].b = o->m_24; b.m_0[1].a = (u32)bf; b.m_0[1].b = n; b.m_0[2].a = (u32)hd; b.m_0[2].b = 4; b.m_68 = 3; b.m_64 = 0; for (int i = 0; i < 3; i++) b.m_64 += b.m_0[i].b; ',
       'b.m_0[0].a = o->m_28; b.m_0[0].b = o->m_24; b.m_0[1].a = (u32)bf; b.m_0[1].b = n; b.m_0[2].a = (u32)hd; b.m_0[2].b = 4; b.m_64 = sizeof(hd) + (o->m_24 + n); b.m_68 = 3; ']
    for h in (H1,H2,H3):
        for b in B:
            for z in (0,1):
                t=s[:fi]+h+s[fi:i]+b+s[j:]
                if z: t=t.replace('Bf* b)','const Bf*)')if False else t.replace('stub_00a46bb8(Dt*, int)','stub_00a46bb8(Dt*, void*)').replace('stub_00a332d8(u64, u32, u32, u32, Bf*)','stub_00a332d8(u64, u32, int, int, Bf*)')
                V.append(t)
    r,D=bat.score(a,V,fl=['-O2']); b=r.index(min(r)); print(a,min(r),r); bat.show(a,D[b],700); open(S+('/gm/u2_%s.cpp' if min(r)==0 else '/keep/hz_%s.cpp')%a,'w').write(V[b])
