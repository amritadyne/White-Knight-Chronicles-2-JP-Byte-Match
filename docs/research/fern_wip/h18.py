import hdr, itertools; from hdr import *
Z='(vector float){0, 0, 0, 0}'
G='static inline vf4 nr(vf4 q) { return vec_madd(q, vec_splat(hk_rsqrt(hk_dot3(q, q)), 0), %s); }\n'%Z
src={}
rf=lambda m,i,k:[f'{m}.c{i}',f'(&{m}.c0)[{i}]',f'{m}.col({i})'][k]
def E(addr,texts):
    r=compile_texts({k:'#include "wkc2.h"\nextern "C" {\n'+HD+v+'\n}\n' for k,v in texts.items()},{k:P.flags_at(addr) for k in texts}); out=[]
    for k,q in r.items():
        if isinstance(q,str) or q is None: out.append((9e9,k,(q or '')[:200])); continue
        ob=Object(q)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{addr:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(addr,F[addr]),reloc_masks(ob,sec,st,sz)); out.append((0 if s[2] else s[0],k,sz))
    return sorted(out)
if __name__=='__main__':
    T={}
    for b in itertools.product((0,2),repeat=3):
      for w in itertools.product((0,1),repeat=3):
        for cr in (0,1):
          for tr in (0,1):
            im='static inline void im(hk_mat3* o, hk_mat3& a, const hk_mat3& b) { hk_mat3 t = a; %s }\n'%' '.join('hk_rot_inv_to((&o->c0)[%d], t, %s);'%(i,rf('b',i,b[i])) for i in (2,1,0))
            if tr: im=im.replace('hk_mat3 t = a;','hk_mat3 t; hk_mat_set(&t, a);')
            c='cross3(p, q)' if cr else 'cross3(%s.v, %s.v)'%(rf('r',0,w[0]),rf('r',1,w[1]))
            T[f'{b}{w}{cr}{tr}']=G+im+'void fn_00e609b4(char* o, hk_mat3& a, hk_mat3& b, const hk_col& x, const hk_col& y) { hk_mat3 r; vf4 p = nr(x.v), q = nr(y.v); %s.v = p; %s.v = q; %s.v = %s; im((hk_mat3*)(o + 32), a, r); im((hk_mat3*)(o + 80), b, r); }'%(rf('r',0,w[0]),rf('r',1,w[1]),rf('r',2,w[2]),c)
    for x in E(0xe609b4,T)[:12]: print(x)
