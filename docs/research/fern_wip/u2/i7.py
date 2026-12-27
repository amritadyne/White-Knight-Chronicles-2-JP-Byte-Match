exec(open(__import__('os').environ['S']+'/u2/i6.py').read().split("v=[]")[0].replace('u32 (*m_8)(int*, %s, void*, u32, int*)','u32 (*m_8)(int*, %s, void*, void*, int*)'))
E=E.replace('&t->m_28, 3,','&t->m_28, &t->m_12,')
E1=E.replace('if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12);','Ws* z = &t->m_12; if (w) *z = *w; else stub_00a3d000(z);').replace('&t->m_28, &t->m_12','&t->m_28, z')
E3='*h = 0; Tm* t = stub_00a3e058(); if (!t) return 3; if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; u32 r = g_0153165c_->m_8(&t->m_8, k, &t->m_28, &t->m_12, &t->m_32); if (r) { stub_00a3de38(t); return r; } *h = t; t->m_4 = 1; return r;'
for ty,m,t in (('u64','y','u64'),('volatile u64','y','u64'),('Sa','2Sa','Sa'),('Sq','2Sq','Sq')):
  o2=[(FF(t,t,inl)+W,x) for x in (E,E1,E3)]
  print(ty)
  go('00a3e0ac','Tm** h, %s k, void* a, const Ws* w'%ty,'PP2Tm%sPvPK2Ws'%m,o2,'u32',700)
B3=B.replace('g_0153165c_->m_20','p20(k, d')
for ty,m,t in (('u64','y','u64'),('Sa','2Sa','Sa'),('Sq','2Sq','Sq')):
 O=[]
 for x in ('u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q) return r; *o = q; if (!b || !stub_00a3ca28(d)) return r; r = 50005; if (d->m_12 != 1) return r; r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r) return r; stub_00a3d0cc(*o, 0, 28); return r;','u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q) goto e; *o = q; if (!b || !stub_00a3ca28(d)) goto e; r = 50005; if (d->m_12 != 1) goto e; r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r) goto e; stub_00a3d0cc(*o, 0, 28); e: return r;','if (g_0153165c_->m_84(k)) return 2; *o = 0; if (!b) return 2; if (!stub_00a3ca28(d)) return 2; if (d->m_12 != 1) return 50005; u32 r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r) return r; stub_00a3d0cc(*o, 0, 28); return r;','if (g_0153165c_->m_84(k)) return 2; *o = 0; if (!b || !stub_00a3ca28(d)) return 2; u32 r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r) return r; stub_00a3d0cc(*o, 0, 28); } return r;'): O.append((DV+FF(t,t,inl)+IN+D1,x))
 print(ty); go('00a3da6c','Dv* d, %s k, void* a, void* b, void* c, int* o'%ty,'P2Dv%sPvS1_S1_Pi'%m,O,'u32',900)
