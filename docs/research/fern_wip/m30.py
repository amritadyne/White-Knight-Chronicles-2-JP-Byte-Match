from hj import *
from hk1 import HKV,O1
import threading
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
HV='''struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
'''
B22='''struct B22 : hkBaseObject { u16 m_mem, m_ref; B22() { m_ref = 1; } virtual ~B22() {} void* operator new(__SIZE_TYPE__ n) { B22* b = static_cast<B22*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22*>(p)->m_mem, 22); } };
'''
D=[]
def F(a_,sym,body,more=(),**o): D.append((a_,sym,body,list(more),o))



SPL='static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }\n'
IQ='static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); }'
import random
FN='struct CF_ { void* m_112; void* m_4; void* m_8; void* m_12; void* m_16; void* m_20; void* m_24; void* m_28; void* m_32; void* m_36; void* m_40; void* m_44; hkBool m_48, m_49, m_50; @{ex} CF_() @{c} }; struct Ds { void rg(const CF_& f, int a, int b) __asm__("fn_00d7ad00"); };\n'
def ords(fl,nul,seed,n=260):
    R=random.Random(seed); out=[]
    base=dict(fl); 
    for z in nul: base[z]=None
    off=lambda m:int(m[2:]) if m!='m_112' else 0
    for t in range(n):
        ks=list(base); ks.sort(key=off)
        mode=t%4
        if mode==0:
            for q in range(R.randint(1,4)):
                i=R.randrange(len(ks)); k=ks.pop(i); ks.insert(R.randrange(len(ks)+1),k)
        elif mode==1:
            i=R.randrange(len(ks)); j=R.randint(i,len(ks)); w=R.randint(0,len(ks)); seg=ks[i:j]; ks=ks[:i]+ks[j:]; ks[w:w]=seg
        else: R.shuffle(ks)
        b=['s.m_48 = true;','s.m_49 = false;','s.m_50 = false;']
        if R.random()<.4: R.shuffle(b)
        s=[ 's.%s = %s;'%(k,'(void*)fn_%s'%base[k] if base[k] else '0') for k in ks]
        r=R.random()
        if r<.3: s=b+s
        elif r<.6: s=s+b
        out.append(' '.join(s))
    return out
for a,f,k in (('00e741a4',('00e7a0f0','00e7a0c4','00e740a8','00e74008','00e73fdc','00e73fb0','00e74868'),8),('00e7a458',('00e7a0f0','00e7a0c4','00e7a144','00e7a024','00e79ff8','00e79fcc','00e7a1f8'),9)):
    fl=dict(zip(('m_112','m_4','m_24','m_28','m_32','m_36','m_44'),f))
    F(a,'._Z1fR2Ds',''.join('extern "C" void fn_%s();'%x for x in f)+FN+'void f(Ds& d) { CF_ s; @{po} d.rg(s, -1, %d); }'%k,ex=['u32 y[3];'],c=['{ m_48 = true; m_49 = false; m_50 = false; }',': m_48(true), m_49(false), m_50(false) {}','{ m_48 = true; m_49 = false; m_50 = false; m_8 = 0; m_12 = 0; m_16 = 0; }'],po=ords(fl,['m_8','m_12','m_16','m_20','m_40'],5))
f=('00e87250','00e87b68','00e87138','00e871c0','00e87050','00e870c8','00e87340','00e875c8')
F('00e8750c','._Z1fR2Dsii',''.join('extern "C" void fn_%s();'%x for x in f)+FN+'void f(Ds& d, int a, int b) { CF_ s; @{po} d.rg(s, a, b); }',ex=['u32 y[3];'],c=['{ m_48 = true; m_49 = false; m_50 = false; }',': m_48(true), m_49(false), m_50(false) {}','{ m_48 = true; m_49 = false; m_50 = false; m_8 = 0; m_12 = 0; m_16 = 0; }'],po=ords(dict(zip(('m_112','m_4','m_8','m_12','m_16','m_20','m_40','m_44'),f)),['m_24','m_28','m_32','m_36'],6))
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
