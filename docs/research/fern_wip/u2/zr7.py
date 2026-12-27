exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
F='struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pp& p) { return *(const ua*)&p; }\n'
def H(kt): return F+'struct Dv { int z[2]; int m_8; int m_12; }; struct Vt { char z[20]; int (*m_20)(int, u64, void*, void*, void*, void*); int y; int (*m_28)(int, u64, void*, void*, void*); int (*m_32)(int, void*, u64, void*); char w[48]; %s (*m_84)(u64); }; extern "C" { extern const Vt* g_0153165c_; }\n'%kt+stub('u32','stub_00a3ca28','Dv*')+stub('void','stub_00a3d0cc','u32, u32, int')
OA=[];OB=[];OC=[]
for kt in ('int','u32'):
 for q,z in (('int q','*o = q;'),('int q','*o = 0;'),('u32 q','*o = q;')):
  for x,y in (('F2','F5'),('F5','F2')):
   for st in ('if (q) return 2;','if (q == 0)'):
    n='if (b && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 1) { r = g_0153165c_->%s; if (r == 0) stub_00a3d0cc(*o, 0, 28); } }'
    def w(c):
      nn=n%c
      return 'u32 r = 2; %s = g_0153165c_->m_84(%s(k)); '%(q,x)+('if (q == 0) { %s %s } return r;'%(z,nn) if '==' in st else 'if (q) return r; %s %s return r;'%(z,nn))
    OA.append((H(kt),w('m_20(d->m_8, %s(k), a, b, c, o)'%y))); OB.append((H(kt),w('m_28(d->m_8, %s(k), a, b, o)'%y)))
    for inn in ('u32 r; %s if (o) { *o = 0; if (g_0153165c_->m_84(%s(k)) == 0) { if (!stub_00a3ca28(d)) return 0; r = 50005; if (d->m_12 == 3) { r = g_0153165c_->m_32(d->m_8, o, %s(k), a); if (r == 0) stub_00a3d0cc(28, 0, 0); } return r; } } return 2;'%('',x,y),'if (!o) return 2; *o = 0; if (g_0153165c_->m_84(%s(k))) return 2; u32 r = 0; if (stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 3) { r = g_0153165c_->m_32(d->m_8, o, %s(k), a); if (r == 0) stub_00a3d0cc(28, 0, 0); } } return r;'%(x,y),'u32 r = 2; if (o) { *o = 0; if (g_0153165c_->m_84(%s(k)) == 0) { r = 0; if (stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 3) { r = g_0153165c_->m_32(d->m_8, o, %s(k), a); if (r == 0) stub_00a3d0cc(28, 0, 0); } } } } return r;'%(x,y)):
     OC.append((H(kt),inn))
A('00a3da6c','Dv* d, Pp k, void* a, void* b, void* c, u32* o','P2Dv2PpPvS2_S2_Pj',OA,'u32',700)
A('00a3d7b4','Dv* d, Pp k, void* a, void* b, u32* o','P2Dv2PpPvS2_Pj',OB,'u32',700)
A('00a3d614','Dv* d, u32* o, Pp k, void* a','P2DvPj2PpPv',OC,'u32',700)
