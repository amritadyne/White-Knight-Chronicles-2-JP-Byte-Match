import os
exec(open(os.environ['S']+'/hk.py').read())
def gen(R):
    c=cls(R).replace(' inline void normalize3()',' inline SR LEN\n inline void normalize3()').replace('LEN',R(['length3() const { vf4 l = dot3(*this)DV; return vec_madd(rsq(l), l, ZERO); }','length3() const { vf4 l = dot3(*this)DV; vf4 r = rsq(l); return vec_madd(r, l, ZERO); }','length3() const { vf4 l = hk_dot3(m, m); return vec_madd(l, rsq(l), ZERO); }']))
    c=c.replace('DV','.v' if 'struct SR' in c else '')
    c=c.replace('struct HV {','static inline float tof(SR s) { return %s; }\nstruct HV {'%('(float)s' if 'struct SR' in c else 'hk_elem(s, 0)'))
    m=R(['struct M { char p[432]; HV lin; inline const HV& getLin() const { return lin; } };','struct M { char p[432]; HV lin; inline const HV* getLin() const { return &lin; } };','struct M2 { char p[224]; HV lin; }; struct M { char p[208]; M2 m; inline const HV& getLin() const { return m.lin; } };','struct M { char p[432]; HV lin; inline HV getLin() const { return lin; } };'])
    b=R(['const HV& v = o->getLin(); return tof(v.length3()) / 1000.0f * 3600.0f;','return tof(o->getLin().length3()) / 1000.0f * 3600.0f;','HV v; v = o->getLin(); return tof(v.length3()) / 1000.0f * 3600.0f;','const HV* v = &o->lin; return tof(v->length3()) / 1000.0f * 3600.0f;','HV v = o->getLin(); float l = tof(v.length3()); return l / 1000.0f * 3600.0f;'])
    if 'HV*' in m: b=b.replace('o->getLin()','(*o->getLin())')
    b=b.replace('o->',R(['o->','a->o->']))
    return '#include "wkc2_vmath.h"\nstruct vecq;\n'+c+m+'\nstruct A { char p[24]; M* o; };\nextern "C" float fn_00f4958c(A* a) {\n    '+('M* o = a->o; ' if ' o->' in ' '+b.replace('(',' ').replace('*','').replace('&','') and 'a->o->' not in b else '')+b+'\n}\n'
