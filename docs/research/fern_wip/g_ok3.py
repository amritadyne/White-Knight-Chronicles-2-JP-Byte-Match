def gen(R,N=3,NM="00c8e314"):
    t='#include "wkc2_vmath.h"\n'
    t+=R(['struct HB { char m; inline HB(bool b) { m = b; } };','struct HB { char m; inline HB(bool b) : m(b) {} };','struct HB { char m; inline HB(bool b) { m = b ? 1 : 0; } inline operator bool() const { return m != 0; } };','struct HB { bool m; inline HB(bool b) { m = b; } };'])+'\n'
    fin=R(['static inline bool fin(const float& f) { return (*(const u32*)&f & 0x7f800000) != 0x7f800000; }','static inline bool fin(const float& f) { return !((*(const u32*)&f & 0x7f800000) == 0x7f800000); }','static inline bool fin(const float& f) { union { float f; int i; } u; u.f = f; return (u.i & 0x7f800000) != 0x7f800000; }','static inline bool fin(const float& f) { return (*(const int*)&f & 0x7f800000) != 0x7f800000; }'])
    t+=fin+'\nstruct Q { union { vf4 v; float f[4]; };\n inline float operator()(int i) const { return f[i]; } inline const float& at(int i) const { return f[i]; }\n'
    c=' && '.join('fin(at(%d))'%i for i in range(N)); n=' || '.join('!fin(at(%d))'%i for i in range(N)); s=' '.join('if (!fin(at(%d))) return false;'%i for i in range(N))
    t+=' inline bool ok() const { '+R(['return %s;'%c,'if (%s) return false; return true;'%n,s+' return true;','if (%s) return true; return false;'%c])+' }\n'
    t+=' inline float len2() const { '+R(['return hk_elem(hk_dot3(v, v), 0);','vf4 d = hk_dot3(v, v); return hk_elem(d, 0);','float r = hk_elem(hk_dot3(v, v), 0); return r;']).replace('hk_dot3','hk_dot%d'%N)+' }\n};\n'
    if N==4: t=t.replace('struct Q','static inline vf4 hk_dot4(vf4 a, vf4 b) { vf4 m = vec_madd(a, b, VF4(0.0f)); m = vec_add(m, vec_sld(m, m, 8)); return vec_add(m, vec_sld(m, m, 4)); }\nstruct Q',1)
    e=R(['__builtin_fabsf(q.len2() - 1.0f) < eps','__builtin_fabsf(1.0f - q.len2()) < eps','eps > __builtin_fabsf(q.len2() - 1.0f)'])
    b=R(['if (q.ok()) return HB(%s); return HB(false);','return HB(q.ok() && %s);','if (!q.ok()) return HB(false); return HB(%s);','if (q.ok()) { bool r = %s; return HB(r); } return HB(false);','if (q.ok()) return HB(%s); else return HB(false);','if (q.ok()) return (%s) ? HB(true) : HB(false); return HB(false);','if (q.ok()) { return %s; } return false;'])%e
    b=b.replace('q.ok()',R(['('+c.replace('at(','q.at(')+')','('+c.replace('at(','q.at(')+')','q.ok()']))
    return t+'extern "C" HB fn_%s(const Q& q, float eps) {\n    %s\n}\n'%(NM,b)
