from gg import *
x=g('00dd0e58'); x=opt(x,'tc',['Tf() {} Tf(const Tf& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; c[3] = o.c[3]; }','Tf() {} Tf(const Tf& o) { c[0].q = o.c[0].q; c[1].q = o.c[1].q; c[2].q = o.c[2].q; c[3].q = o.c[3].q; }']); print(x)
for a in ('00f77a38','00f77f78'):
    x=g(a)
    x=opt(x,'mu',['Qv x; x.rd(a.r, b.t); t.q = vec_add(a.t.q, x.q); s.q = vec_madd(a.s.q, b.s.q, z4()); r.qm(a.r, b.r);','const V4 sc = vec_madd(a.s.q, b.s.q, z4()); Qv x; x.rd(a.r, b.t); t.q = vec_add(a.t.q, x.q); r.qm(a.r, b.r); s.q = sc;','const V4 sc = vec_madd(a.s.q, b.s.q, z4()); Qv x; x.rd(a.r, b.t); t.q = vec_add(a.t.q, x.q); s.q = sc; r.qm(a.r, b.r);'])
    x=x.replace("QM.replace(","QM.replace('V4 w = vec_splat(r.q, 3); V4 d = vec_splat(@{ds}, 0); V4 c =','@{ro}').replace('z4())); V4 x = vec_madd(v.q, vec_madd(w','z4())); @{rp} V4 x = vec_madd(v.q, vec_madd(w').replace(",1)
    x=x[:-1]+",ro=['V4 d = vec_splat(@{ds}, 0); V4 w = vec_splat(r.q, 3); V4 c =','V4 w = vec_splat(r.q, 3); V4 c =','V4 c ='],rp=['','V4 d = vec_splat(@{ds}, 0);','V4 d = vec_splat(@{ds}, 0); V4 w = vec_splat(r.q, 3);','V4 w = vec_splat(r.q, 3); V4 d = vec_splat(@{ds}, 0);'])"
    print(x)
x=g('00ef7c78').replace('hkW a, b, c;','struct Q3 { hkV a, b, c; Q3() {} } q;')
x=x.replace('struct P0 { u64 z[4]; float m_32; u32 y[15]; }; struct Pi : P0 {','@{p0} struct Pi { @{p1}').replace('Pi i = *p->m_8->m_116; i.m_32','Pi i(*p->m_8->m_116); ((float*)&i)[8]')
x=x[:-1]+",p0=['struct D6 { u64 a, b; };','struct D6 { u64 a[6]; };','struct D6 { u64 a[4]; }; struct D7 { float f; u32 a; u64 b[7]; };','struct D6 { u64 a[8]; }; struct D7 { u64 b[4]; };','struct D6 { u64 a[4]; }; struct D7 { u64 a[2]; };'],p1=['D6 a[6];','D6 a, b;','D6 a; D7 b;','D6 a; D7 b, c, d, e;','D6 a, b, c, d, e, f;'])"
print(x)
for a in ('00db33a0','00dd2028'):
    x=g(a); x=opt(x,'ng',['','m_144.sn(i.m_144);']).replace('Fi g(i);','Fi g(i); @{n2}').replace("CL+'","CL.replace('hkV m_16;','@{pt}')+'")
    print(x[:-1]+",n2=['g.m_144.sn(i.m_144);','const hkV& p = i.m_144; g.m_144.sn(p);'],pt=['hkV m_16;'])")
print(g('00d825b8').replace('float m_32[4], m_48[4], m_64[4];','hkVector4 v[3]; const float* vp() const { return (const float*)v; }').replace("(s->m_32, s->m_48, s->m_64,","(@{v},")[:-1]+",v=['(const float*)&s->v[0], (const float*)&s->v[1], (const float*)&s->v[2]','s->vp(), s->vp() + 4, s->vp() + 8'])")
