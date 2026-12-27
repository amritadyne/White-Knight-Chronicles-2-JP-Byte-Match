from gg import *
x=g('00dd0e58'); x=opt(x,'tc',['Tf() {} Tf(const Tf& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; c[3] = o.c[3]; }','Tf() {} Tf(const Tf& o) { *this = o; } Tf& operator=(const Tf& o) { hkV a = o.c[0], b = o.c[1], d = o.c[2], e = o.c[3]; c[0] = a; c[1] = b; c[2] = d; c[3] = e; return *this; }']); print(x)
x=g('00ef7c78').replace('Q3() {}','Q3() {} Q3(const Q3& o) : @{qc} {}')
print(x[:-1]+",qc=['a(o.a), b(o.b), c(o.c)','z_(0)'])".replace(",'z_(0)'",""))
for a in ('00db33a0','00dd2028'):
    x=g(a); x=opt(x,'n2',['g.m_144.sn(i.m_144);','const hkV& p = i.m_144; g.m_144.sn(p);']); x=opt(x,'ng',[''])
    x=x.replace("CL.replace(","CL.replace('Fi(const Li& i) : Li(i) {','Fi(const Li& i) @{ct}').replace('struct Fi','@{k2} struct Fi').replace(",1)
    x=x[:-1]+",ct=[': Li(i) {','{ Li::operator=(i);','{ static_cast<Li&>(*this) = i;'],k2=[''])"
    if a=='00db33a0': x=x.replace('l1(b, a, g, fc, &fs)','l1(b, a, @{ga}, fc, &fs)').replace('l1(b, a, g, fc, 0)','l1(b, a, @{ga}, fc, 0)')[:-1]+",ga=['g','static_cast<const Li&>(g)'])"
    print(x)
print(g('00d825b8').replace('hkVector4 v[3];','__attribute__((aligned(16))) float v[3][4];').replace('struct Sh {','struct V3 { V4 q; }; struct Sh {').replace('(const float*)&s->v[0], (const float*)&s->v[1], (const float*)&s->v[2]','s->v[0], s->v[1], s->v[2]'))
