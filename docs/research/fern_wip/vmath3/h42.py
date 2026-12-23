from h41 import *
T={}
def mk(p,ext,arg,m2='m_[2]',m8='m_[8]',tpl=''):
    q=QM.replace('extern vu4 g_masks[16];\n',ext if 'G' in tpl else '').replace('static inline void hk_quat_mat(hk_mat3& o, const hk_col& p)',('' if tpl in('','G') else tpl+' ')+'static inline void hk_quat_mat(hk_mat3& o, const hk_col& p'+(', '+p if p else '')+')').replace('g_masks[2]',m2).replace('g_masks[8]',m8)
    return H.replace('extern "C" {','').replace('#include "wkc2_vmath.h"','extern "C" {\n#include "wkc2_vmath.h"\n}')+q+('' if 'G' in tpl else ext)+'extern "C" {\nvoid fn_00c8ba00(hk_col* o, const hk_mat3& m);\nvoid fn_00c8963c(hk_mat3& o) { hk_col t; fn_00c8ba00(&t, o); hk_quat_mat(o, t'+(', '+arg if arg else '')+'); }\n}\n'
T['ptr']=mk('const vu4* m_','extern vu4 g_x[16];\n','g_x')
T['ref']=mk('const vu4 (&m_)[16]','extern vu4 g_x[16];\n','g_x')
T['refs']=mk('const hk_masks& m_','extern hk_masks g_x;\n','g_x','m_.m[2]','m_.m[8]').replace('#define Z','struct hk_masks { vu4 m[16]; };\n#define Z')
T['two']=mk('const vu4& a_, const vu4& b_','extern vu4 g_x[16];\n','g_x[2], g_x[8]','a_','b_')
T['twov']=mk('vu4 a_, vu4 b_','extern vu4 g_x[16];\n','g_x[2], g_x[8]','a_','b_')
if __name__=='__main__':
    go(0xc8963c,T,6)
    b=H.replace('#include "wkc2_vmath.h"',''); print(repr(H[:200]))
    from common import *; o=Original(); t=o.toc(0xc8963c) if hasattr(o,'toc') else None; print(t)
