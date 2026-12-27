from gg import *
x=g('00dba9b0'); x=opt(x,'c1',['const hkV& ps = a.m_8->col(3); const Cv* t = b.m_0; const Cv* s = a.m_0; hkV tr[3];','const Cv* t = b.m_0; const hkV& ps = a.m_8->col(3); const Cv* s = a.m_0; hkV tr[3];'])
x=opt(x,'c2',['Rs r;'])
x=opt(x,'r',['return 1 + (e != 0);','const u32 k = e != 0; return k + 1;','const bool k = e != 0; return k + 1;','return e != 0 ? 2 : 1;'])
x=opt(x,'o',['const V4 nn = r.n.q; o->p.q = vec_madd(nn, spl(t->m_16 - r.d), ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = r.d - sum;','const V4 k0 = spl(t->m_16 - r.d); const V4 nn = r.n.q; o->p.q = vec_madd(nn, k0, ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = r.d - sum;','o->p.q = vec_madd(r.n.q, spl(t->m_16 - r.d), ps.q); hkV& on = o->n; on.q = r.n.q; ((float*)&on)[3] = r.d - sum;'])
print(x.replace('const int e = fn_00ede444(ps','const @{et} e = fn_00ede444(ps').replace('extern "C" int fn_00ede444','extern "C" @{et} fn_00ede444')[:-1]+",et=['int','long','s64'])")
