def gen(R):
    t='#include "wkc2_vmath.h"\nextern vu4 g_masks[16];\n'
    k=R(range(6))
    if k>=3:
        t+='struct R3 { hk_col c0, c1, c2; inline hk_col& col(int i) { return (&c0)[i]; } inline void setc(int i, vf4 x) { (&c0)[i].v = x; } };\n'; C=[['o->col(%d).v','(&o->c0)[%d].v','(&(*o).c0)[%d].v'][k-3]%i for i in range(3)]
    elif k==0: t+='struct R3 { hk_col c[3]; };\n'; C=['o->c[0].v','o->c[1].v','o->c[2].v']
    elif k==1: t+='struct R3 { vf4 c0, c1, c2; };\n'; C=['o->c0','o->c1','o->c2']
    else: t+='struct R3 { hk_col c0, c1, c2; };\n'; C=['o->c0.v','o->c1.v','o->c2.v']
    t+='static inline vf4 sel(vf4 a, vf4 b, int m) { return vec_sel(a, b, g_masks[m]); }\n' if R([0,1]) else 'static inline vf4 sel(vf4 a, vf4 b, int m) { vu4 k = g_masks[m]; return vec_sel(a, b, k); }\n'
    ss={'q2':'vf4 q2 = vec_add(q, q);','w':'vf4 w = vec_splat(q, 3);','y':'vf4 y = vec_perm(q, q, VM_YZXW);','z':'vf4 z = vec_perm(q, q, VM_ZXYW);','y2':'vf4 y2 = vec_perm(q2, q2, VM_YZXW);','z2':'vf4 z2 = vec_perm(q2, q2, VM_ZXYW);'}
    o=R(['q2 y z y2 z2 w','q2 y y2 z z2 w','q2 w y z y2 z2','w q2 y z y2 z2','q2 w y y2 z z2','y z q2 y2 z2 w','q2 y2 z2 y z w'])
    b=' '.join(ss[x] for x in o.split())
    b+=' vf4 t0 = vec_madd(y2, w, VF4(0.0f)); vf4 t1 = vec_nmsub(y, y2, VF4(1.0f)); vf4 t2 = vec_madd(y, q2, VF4(0.0f));'  if 1 else ''
    ms=['t0 = vec_madd(z, q2, t0);','t1 = vec_nmsub(z, z2, t1);','t2 = vec_nmsub(z2, w, t2);']
    p=R([(0,1,2),(1,2,0),(2,1,0),(2,0,1),(1,0,2),(0,2,1)]); b+=' '+' '.join(ms[i] for i in p)
    X,Z=8,2
    f=R(range(3))
    s1=['t0, t1','t1, t2','t2, t0']; s2=['t2','t0','t1']
    p=R([(0,1,2),(0,2,1),(1,0,2),(2,1,0)])
    if f==0:
        b+=' '+' '.join('%s = sel(sel(%s, %d), %s, %d);'%(C[i],s1[i],X,s2[i],Z) for i in p)
    elif f==1:
        b+=' '+' '.join('vf4 r%d = sel(%s, %d);'%(i,s1[i],X) for i in p)+' '+' '.join('%s = sel(r%d, %s, %d);'%(C[i],i,s2[i],Z) for i in p)
    else:
        b+=' vu4 mx = g_masks[8]; vu4 mz = g_masks[2]; '+' '.join('%s = vec_sel(vec_sel(%s, mx), %s, mz);'%(C[i],s1[i],s2[i]) for i in p)
    t+=R(['void fn_00c8945c(R3* o, const hk_col& p) { vf4 q = p.v;','void fn_00c8945c(R3* o, const vf4& q) {','static inline void set(R3* o, vf4 q) { '+b+' }\nvoid fn_00c8945c(R3* o, const hk_col& p) { set(o, p.v); }\n//'])+' '+b+' }\n'
    return t if False else t.replace('void fn_','extern "C" void fn_')
