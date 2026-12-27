import os
s=open(os.environ['S']+'/u2/zq3.py').read(); s1=open(os.environ['S']+'/u2/zq1.py').read(); exec(s1[:s1.index("# 332d8")]); s=s.replace("open(","open(")
S1=s1
exec(S1[S1.index("h='struct Ad { int m_0;"):S1.index("O=[]\nfor f in ('fn")])
F='struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
O=[]
for f in ('fn_00a3cfac','stub_00a3cfac'):
 for q in ('','const u8* q = a->m_4;'):
  s8=('a->m_4[%d]' if not q else 'q[%d]')
  cp=' '.join('((u8*)&i)[%d] = %s;'%(k,s8%k) for k in range(4))
  for cp2 in (cp,'__builtin_memcpy(&i, a->m_4, 4);'):
   for z in ('*(u64*)&i = 0;','*(ua*)&i = 0;','*(volatile u64*)&i = 0;'):
    cp3=cp2.replace('a->m_4, 4','a->m_4 + 4, 4').replace('[3];','[7];').replace('m_4[2]','m_4[6]').replace('m_4[1]','m_4[5]').replace('m_4[0]','m_4[4]')
    for x,y in (('F2','F5'),('F2','F2')):
     c3='%s(&i, a->m_4); r = g_01531668_->m_152(g_014313c0_->m_8, F2(i), p);'%f
     c8='%s %s g_01531668_->m_152(g_014313c0_->m_8, %s(i), p); %s r = g_01531668_->m_152(g_014313c0_->m_8, %s(i), p);'%(z,cp2,x,cp3,y)
     bd='r = 2; if (a->m_0 == 3) { %s } else if (a->m_0 == 8) { %s }'%(c3,c8)
     O.append((F+h.replace('char m_4[16]','u8 m_4[16]'),'if (!a) return 3; Pp i; u32 r = 0; if (g_01531688_[0] && g_01531668_) { u32 p = a->m_20; %s %s } return stub_00a2e6f8(r);'%(q,bd)))
A('00a31e14','const Ad* a','PK2Ad',O,'u32',1100)
