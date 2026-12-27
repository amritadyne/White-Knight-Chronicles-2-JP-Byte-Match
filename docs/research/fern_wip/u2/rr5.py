from rr3 import *
import itertools
z=open('/home/user/land/src/game/sg_00a4ab9c.cpp').read().replace('_00a4ab9c',''); H0=z[:z.index('u32 f(u32 h')]
print(H0[-900:])
T=['u32','u64','int']
def mk(a,sym,sig,mem,body):
    V=[]
    for E,R,M,X,P in itertools.product(T,('u32','u64'),T,T,('u32','u64')):
        H=re.sub(r'static \w+ __attribute__\(\(noinline\)\) stub_00a4a400\(\) \{ \w+ r;','static %s __attribute__((noinline)) stub_00a4a400() { %s r;'%(E,E),H0)
        H=H.replace('stub_00a4957c(u32)','stub_00a4957c(%s)'%P) if 0 else H
        H+='struct Cm { char z0[8]; int m_8; char z1[108]; void* m_120; char z2[16]; M (*m_140)(u32, u32); char z3[8]; M (*m_152)(void*, u32, u32, void*, u32); char z4[12]; u32 (*m_168)(void*, u32); M (*m_172)(void*, u32); M (*m_176)(void*, u32); };\n'.replace('M (',M+' (')
        for k in (0,1):
            if k==0: b='X r = 2; r = stub_00a4a400(); if (r) return (u32)r; r = 2; BODY stub_00a4a448(); return (u32)r;'
            if k==1: b='X e = stub_00a4a400(); if (!e) { X r = 2; BODY stub_00a4a448(); e = r; } return (u32)e;'
            if P=='u64': b=b.replace('return (u32)','return ')
            V.append(H+'%s f(%s) { %s }\n// as %s %s\n'%(R,sig,b.replace('BODY',body).replace('X ',X+' '),sym,a))
    V=list(dict.fromkeys(V)); go2(a,V,['-O2'],'u2',500)
mk('00a4ac80','._Z1fjPv','u32 h, void* q','', 'Cm* c = (Cm*)stub_00a4957c(h); if (c && q && c->m_120) r = c->m_176(c, (u32)q);')
mk('00a4ae24','._Z1fjPv','u32 h, void* q','', 'Cm* c = (Cm*)stub_00a4957c(h); if (c) r = c->m_172(c, (u32)q);')
mk('00a4c090','._Z1fjPv','u32 h, void* q','', 'Cm* c = (Cm*)stub_00a4957c(h); if (c) { r = 3; if (c->m_140) r = c->m_140(h, (u32)q); }')
