import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
J=[]
D='#include "wkc2.h"\nstruct gcm_ctx { u32* beg; u32* end; u32* cur; int (*cb)(gcm_ctx*, u32); };\nstatic inline void put2(gcm_ctx* c_, u32 a, u32 b) { u32* p_ = c_->cur; p_[0] = a; p_[1] = b; c_->cur = p_ + 2; }\n'
B=['if (c_->cur + 4 > c_->end) { if (c_->cb(c_, 4) != 0) return; } u32* p_ = c_->cur; p_[0] = K0; p_[1] = E; c_->cur = p_ + 2; p_ = c_->cur; p_[0] = K1; p_[1] = b; c_->cur = p_ + 2;',
'if (c_->cur + 4 > c_->end) { if (c_->cb(c_, 4) != 0) return; } u32* p_ = c_->cur; p_[0] = K0; p_[1] = E; p_ += 2; p_[0] = K1; p_[1] = b; p_ += 2; c_->cur = p_;',
'if (c_->cur + 4 > c_->end) { if (c_->cb(c_, 4) != 0) return; } put2(c_, K0, E); put2(c_, K1, b);']
for b in B:
  for e in ('(a << 4) & 0xff0','(a & 0xff) << 4'):
    J.append((D+'extern "C" void fn_00b8d1e0(gcm_ctx* c_, u32 a, u32 b) { %s }\n'%b.replace('E',e),(b,e)))
for a,k0,k1 in (('00b8d1e0',0x41d6c,0x41d74),('00b8d04c',0x40064,0x4006c),('00b8cf90',0x40064,0x40068)):
  K=[(j[0].replace('00b8d1e0',a).replace('K0',hex(k0)).replace('K1',hex(k1)),j[1]) for j in J]
  R=run(a,'fn_'+a,K,['-O2']); keep(a,'fn_'+a,'u2',R,K)
a='00f06a20'; J=[]
s=open('src/perm/hkpSphereShape_4.cpp').read()
P=s[:s.index('struct unk_')]
for o in ('a2->f_90 = f0 * a0->f_0;','float r = f0 * a0->f_0; a2->f_90 = r;'):
  J.append((P+'''struct unk_00f06a20_l { union { float v_float; vec v_vec; } f_0; };
struct unk_00f06a20_a0 { float f_0; float f_4; char pad_8[8]; vec f_10; u8 f_20; };
struct unk_00f06a20_a2 { char pad_0[80]; u8 f_50; char pad_51[47]; vec f_80; float f_90; };
void fn_00f06a20(unk_00f06a20_a0* a0, float f0, unk_00f06a20_a2* a2) { unk_00f06a20_l l; %s a2->f_80 = a0->f_10; ((vec*)(&a2->f_50))[0] = ((vec*)(&a0->f_20))[0]; FIELD(vec, (&a2->f_50), 16) = FIELD(vec, (&a0->f_20), 16); FIELD(vec, (&a2->f_50), 32) = FIELD(vec, (&a0->f_20), 32); l.f_0.v_float = a2->f_90 / a0->f_4; fn_00cc0324((void*)((&a2->f_50)), (vector float)(l.f_0.v_vec)); }
}
'''%o,o))
  J.append((J[-1][0].replace('a2->f_90 / a0->f_4','v / a0->f_4').replace(o,'float v = f0 * a0->f_0; a2->f_90 = v;'),o+'v'))
  J.append((J[-1][0].replace('float v = f0','float v0 = a0->f_4; float v = f0').replace('v / a0->f_4','v / v0'),o+'v0'))
R=run(a,'fn_'+a,J,HF); keep(a,'fn_'+a,'hk3',R,J)
a='00cf2968'; s=rd('hk3_00cdd06c').replace('00cdd06c',a); i=s.index('struct OT_'+a); J=[]
for t in ('struct OT_X : Tr_X { hkReferencedObject_X* m_8; hkArray_X<Pr_X> m_12; Mp_X m_24; u32 y; Mp_X m_40; virtual ~OT_X(); virtual void o0(); };\nOT_X::~OT_X() { rl(m_8); }\n','struct Mq_X { u32 a[4]; void d() __asm__("fn_00cb8e40"); ~Mq_X() { d(); } }; struct OT_X : Tr_X { hkReferencedObject_X* m_8; hkArray_X<Pr_X> m_12; Mq_X m_24; Mq_X m_40; virtual ~OT_X(); virtual void o0(); };\nOT_X::~OT_X() { rl(m_8); }\n'):
  J.append((s[:i]+'extern "C" void fn_00c922e8(void*); static inline void rl(void* p) { fn_00c922e8(p); }\n'+t.replace('X',a),t[:30]))
sy='_ZN11OT_%sD0Ev'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00e8750c'; s=open('src/game/'+os.popen('grep -rl 00e741a4 src/game --include=*.cpp').read().split()[0].split('/')[-1]).read().split('// as')[0].replace('00e741a4',a)
s=s[:s.index('void f_'+a)]
for z in ('00e875c8','00e87250','00e87b68','00e87050','00e870c8','00e87340','00e87138','00e871c0'): s='extern "C" void fn_%s();\n'%z+s
J=[]
# offsets: 0:e87250 4:e87b68(116) 8:e87138(120) 12:e871c0(124) 16:e87050(128) 20:e870c8(132) 40:e87340(152) 44:e875c8(156)
o4=['o.m_0 = fn_00e87250;','o.m_44 = fn_00e875c8;','o.m_40 = fn_00e87340;','o.m_8 = fn_00e87138;','o.m_12 = fn_00e871c0;','o.m_16 = fn_00e87050;','o.m_20 = fn_00e870c8;','o.m_24 = 0;','o.m_28 = 0;','o.m_32 = 0;','o.m_36 = 0;','o.m_4 = fn_00e87b68;','o.m_48 = 1;']
for z in (0,1):
  J.append((s+'void f_%s(Dp_%s* d, int a, int b) { Fu_%s o; %s d->rg(o, a, b); }\n'%(a,a,a,' '.join(o4)),z))
sy='_Z10f_%sP11Dp_%sii'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
