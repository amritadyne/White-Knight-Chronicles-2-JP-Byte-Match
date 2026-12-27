import os
s=open(os.environ['S']+'/u2/zr7.py').read(); exec(s[:s.index("OA=[]")])
OC=[]
T='r = g_0153165c_->m_32(d->m_8, o, %s(k), a); if (r == 0) stub_00a3d0cc(28, 0, 0);'
for kt in ('int','u32'):
 for x,y in (('F2','F5'),('F5','F2')):
  t=T%y; m='g_0153165c_->m_84(%s(k))'%x
  for b in ('u32 r = 2; if (o) { *o = 0; if (%s == 0 && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 3) { %s } } } return r;'%(m,t),
    'if (!o) goto bad; *o = 0; if (%s) goto bad; if (!stub_00a3ca28(d)) goto bad; { u32 r = 50005; if (d->m_12 == 3) { %s } return r; } bad: return 2;'%(m,t),
    'if (!o) return 2; *o = 0; if (%s || !stub_00a3ca28(d)) return 2; u32 r = 50005; if (d->m_12 == 3) { %s } return r;'%(m,t),
    'if (!o) return 2; *o = 0; if (%s == 0) { if (stub_00a3ca28(d)) { u32 r = 50005; if (d->m_12 == 3) { %s } return r; } } return 2;'%(m,t),
    'if (o) { *o = 0; if (%s == 0) { if (stub_00a3ca28(d)) { u32 r = 50005; if (d->m_12 == 3) { %s } return r; } } } return 2;'%(m,t)):
   OC.append((H(kt),b))
A('00a3d614','Dv* d, u32* o, Pp k, void* a','P2DvPj2PpPv',OC,'u32',900)
