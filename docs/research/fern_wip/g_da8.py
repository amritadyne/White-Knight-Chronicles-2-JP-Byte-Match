import os
exec(open(os.environ['S']+'/hk.py').read())
def gen(R):
    b=R(['HV u; u.setSub4(*b, *a); HV v; v.setSub4(*c, *b); o->setCross(u, v); o->normalize3();','HV u, v; u.setSub4(*b, *a); v.setSub4(*c, *b); HV n; n.setCross(u, v); n.normalize3(); *o = n;','HV u, v; v.setSub4(*c, *b); u.setSub4(*b, *a); o->setCross(u, v); o->normalize3();','HV u, v; v.setSub4(*c, *b); u.setSub4(*b, *a); HV n; n.setCross(u, v); n.normalize3(); *o = n;'])
    return '#include "wkc2_vmath.h"\nstruct vecq;\n'+cls(R)+'extern "C" void fn_00da0858(const HV* a, const HV* b, const HV* c, HV* o) {\n    '+b+'\n}\n'
