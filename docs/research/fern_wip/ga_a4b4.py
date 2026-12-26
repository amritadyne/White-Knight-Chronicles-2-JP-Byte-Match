from nv2 import *
F.clear()
def gen(g):
    rc=g.rc
    dt='const u32* d'
    I=lambda: rc(['int','u32'])
    cps=['for (IT i = 0; i < 16; i++) w[i] = *(const u32*)((u32)d + i * 4); ','for (IT i = 0; i < 16; i++) w[i] = *(const u32*)((const u8*)d + i * 4); ','for (IT i = 0; i < 16; i++) w[i] = ((const u32*)d)[i]; ','IT i; for (i = 0; i < 16; i++) *(u32*)((u8*)w + i * 4) = *(const u32*)((const u8*)d + i * 4); ','for (IT i = 0; i < 16; i++) w[i] = *(volatile const u32*)&((const u32*)d)[i]; ','for (IT i = 0; i < 16; i++) { u32 x = ((const u32*)d)[i]; w[i] = x; } ','for (IT i = 0; i < 16; i++) *(volatile u32*)&w[i] = ((const u32*)d)[i]; ','for (IT i = 0; i < 16; ++i) { const u8* p = (const u8*)d + i * 4; w[i] = *(const u32*)p; } ']
    cp=rc(cps).replace('IT',I())
    inl=rc([0,1])
    f0=lambda x:'(ROR(%s, 7) ^ ROR(%s, 18) ^ (%s >> 3))'%(x,x,x) if not inl else 's0(%s)'%x
    f1=lambda x:'(ROR(%s, 17) ^ ROR(%s, 19) ^ (%s >> 10))'%(x,x,x) if not inl else 's1(%s)'%x
    o=rc([0,1]); W=lambda k:'w[i + %d]'%(k+16) if o else 'w[i - %d]'%-k
    tm=[f1(W(-2)),W(-7),f0(W(-15)),W(-16)]; g.sh(tm)
    asc=rc(['%s + %s + %s + %s','(%s + %s) + (%s + %s)'])%tuple(tm)
    ex=('for (%s i = 0; i < 48; i++) w[i + 16] = '%I() if o else 'for (%s i = 16; i < 64; i++) w[i] = '%I())+asc.replace('w[i + 0]','w[i]')+'; '
    e1='(ROR(e, 6) ^ ROR(e, 11) ^ ROR(e, 25))' if not inl else 'S1(e)'; a1='(ROR(a, 2) ^ ROR(a, 13) ^ ROR(a, 22))' if not inl else 'S0(a)'
    t=['h',e1,'('+rc(CH)+')','K[i]','w[i]']; g.sh(t)
    k=rc([0,0,1,2,3])
    t1={0:'%s + %s + %s + %s + %s',1:'(%s + %s) + (%s + %s) + %s',2:'(%s + %s) + (%s + (%s + %s))',3:'(%s + %s + %s) + (%s + %s)'}[k]%tuple(t)
    t2=rc(['%s + %s','%s + %s'])%tuple(g.sh([a1,rc(MJ)]))
    rot=rc(['h = g; g = f_; f_ = e; e = dd + t1; dd = c; c = b; b = a; a = t1 + t2; ','h = g; g = f_; f_ = e; e = t1 + dd; dd = c; c = b; b = a; a = t2 + t1; '])
    ty=rc(['u32 t1 = %s; u32 t2 = %s; ','u32 t1, t2; t1 = %s; t2 = %s; '])%(t1,t2)
    st=rc([0,0,1,2,3])
    nm='a b c dd e f_ g h'.split()
    if st==0: pre='u32 '+', '.join('%s = s[%d]'%(n,i) for i,n in enumerate(nm))+'; '
    elif st==1: pre='u32 a, b, c, dd, e, f_, g, h; '+' '.join('%s = s[%d];'%(n,i) for i,n in enumerate(nm))+' '
    elif st==2: pre='u32* q = s; u32 '+', '.join('%s = q[%d]'%(n,i) for i,n in enumerate(nm))+'; '
    else: pre='u32 '+', '.join('*p%d = &s[%d]'%(i,i) for i in range(8))+'; u32 '+', '.join('%s = *p%d'%(n,i) for i,n in enumerate(nm))+'; '
    post=' '.join(('s[%d] += %s;' if st!=3 else '*p%d += %s;')%(i,n) for i,n in enumerate(nm))
    if rc([0,0,1]): post=' '.join('s[%d] = %s;'%(i,'s[%d] + %s'%(i,n)) for i,n in enumerate(nm))
    lp=rc(['for (%s i = 0; i < 64; i++) '%I(),'for (%s i = 0; i != 64; i++) '%I()])
    h='''static inline u32 s0(u32 x) { return ROR(x, 7) ^ ROR(x, 18) ^ (x >> 3); }
static inline u32 s1(u32 x) { return ROR(x, 17) ^ ROR(x, 19) ^ (x >> 10); }
static inline u32 S0(u32 x) { return ROR(x, 2) ^ ROR(x, 13) ^ ROR(x, 22); }
static inline u32 S1(u32 x) { return ROR(x, 6) ^ ROR(x, 11) ^ ROR(x, 25); }
''' if inl else ''
    d=rc(['u32 w[64]; ','u32 w[64]; ','volatile u32 w[64]; '])
    order=rc([0,1])
    return '#include "wkc2.h"\n'+M+h+'void f(u32* d, u32* s) { %s%s}'.replace('u32* d',dt).replace('f(const u32* d','f(const u32* d')%(d,(cp+ex+pre if not order else pre+cp+ex)+lp+'{ %s%s} %s'%(ty,rot,post))
