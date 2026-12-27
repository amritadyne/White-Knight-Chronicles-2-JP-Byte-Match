from alt2 import R
import os,re,itertools,bat,kp
S=os.environ['S']; t=open(S+'/hkok/00e525f0.cpp').read(); t=t[t.index('#include <altivec.h>') if '#include <altivec.h>' in t else t.index('typedef vector float V4;'):]
i=t.index('void Cm::sm('); h=t[:i]; h=h.replace('Md() { m_0 = 28; m_16 = 64; }','Md() { m_0 = 24; m_16 = 64; }').replace('void sm(En* e, int i, Cd* d, const hkV& a, const hkV& b)','void sm(En* e, Cd* d, const hkV& s)').replace('struct Md {','static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Md {',1)
h=h.replace('struct hkV { V4 q;','struct hkV { V4 q; void sa(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; q = vec_splat(u.q, 0); } float& operator()(int i) { return ((float*)&q)[i]; }')
O=[]
Z=['if (%s == 0.0f && %s == 0.0f) { %s = 1.0f; %s = 1.0f; }']
for (a,b),neg,sp,ctor in itertools.product([('m->m_32(3)','m->m_48(3)'),('((float*)&m->m_32)[3]','((float*)&m->m_48)[3]'),('*((float*)&m->m_32 + 3)','*((float*)&m->m_48 + 3)')],[0,1],['m->%s.q = spl(1.0f);','m->%s.sa(1.0f);'],[0]):
    z=Z[0]%(a,b,a,b)
    e1='if (c->m_20 == e) m->m_32 = s; else m->m_48 = s; '+z
    e2='if (c->m_20 == e) { m->m_32 = s; %s } else { %s m->m_48 = s; }'%(sp%'m_48',sp%'m_32')
    if neg: b_='if (!m) { m = new Md; fn_00e3c220(c, d, m); %s } else { %s }'%(e2,e1)
    else: b_='if (m) { %s } else { m = new Md; fn_00e3c220(c, d, m); %s }'%(e1,e2)
    for q in ['','r']:
        O.append(h+'void Cm::sm(En* e, Cd* d, const hkV& s) { Ci* c = ci(); if (!c) return; d->ty(); tm("TtSetMassChang"); Md* m = fn_00e3b2f0(c, 24); '+b_+' tm("Et"); }\n// as ._ZN2Cm2smEP2EnP2CdRK3hkV 00e51c50\n')
r,D=bat.score('00e51c50',O); k=min(range(len(r)),key=lambda i:r[i]); print(r,getattr(bat.comp,'err','')[:300])
if r[k]<999: bat.show('00e51c50',D[k],1500); open(S+'/keep/hj_00e51c50.cpp','w').write(O[k])
if r[k]==0: print(kp.keep('00e51c50',O[k]))
