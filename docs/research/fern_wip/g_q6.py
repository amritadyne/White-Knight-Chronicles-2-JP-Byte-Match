def gen(R):
    t='#include "wkc2_vmath.h"\nextern vu4 g_masks[16];\n#define Z VF4(0.0f)\n'
    mt=R(['vu4','vf4'])
    q=R(['p.v','q'])
    st={}
    st['q']='vf4 q = p.v;' if q=='q' else ''
    st['q2']=f'vf4 q2 = vec_add({q}, {q});'
    st['w']=f'vf4 w = vec_splat({q}, 3);'
    A,B='VM_YZXW','VM_ZXYW'
    st['y']=f'vf4 y = vec_perm({q}, {q}, {A});'
    st['z']=f'vf4 z = vec_perm({q}, {q}, {B});'
    st['y2']=f'vf4 y2 = vec_perm(q2, q2, {A});'
    st['z2']=f'vf4 z2 = vec_perm(q2, q2, {B});'
    st['one']=R(['','vf4 one = VF4(1.0f);']); one='one' if st['one'] else 'VF4(1.0f)'
    ip=R([0,1,2])
    c=lambda a,b:R([f'{a}, {b}',f'{b}, {a}'])
    if ip==0:
        st['t2']=f'vf4 t2 = vec_nmsub({c("z2","w")}, vec_madd({c("y","q2")}, Z));'
        st['t1']=f'vf4 t1 = vec_nmsub({c("z","z2")}, vec_nmsub({c("y","y2")}, {one}));'
        st['t0']=f'vf4 t0 = vec_madd({c("z","q2")}, vec_madd({c("y2","w")}, Z));'
        order=[['t2','t1','t0'],['t0','t1','t2'],['t1','t2','t0'],['t0','t2','t1'],['t1','t0','t2'],['t2','t0','t1']][R(range(6))]
        ts=[st[k] for k in order]
    elif ip==1:
        a=[f'vf4 t2 = vec_madd({c("y","q2")}, Z);',f'vf4 t1 = vec_nmsub({c("y","y2")}, {one});',f'vf4 t0 = vec_madd({c("y2","w")}, Z);']
        b=[f't2 = vec_nmsub({c("z2","w")}, t2);',f't1 = vec_nmsub({c("z","z2")}, t1);',f't0 = vec_madd({c("z","q2")}, t0);']
        P=[(0,1,2),(2,1,0),(1,0,2),(1,2,0),(0,2,1),(2,0,1)]
        i,j=R(P),R(P); ts=[a[k] for k in i]+[b[k] for k in j]
    else:
        a=[f'vf4 u2 = vec_madd({c("y","q2")}, Z);',f'vf4 u1 = vec_nmsub({c("y","y2")}, {one});',f'vf4 u0 = vec_madd({c("y2","w")}, Z);']
        b=[f'vf4 t2 = vec_nmsub({c("z2","w")}, u2);',f'vf4 t1 = vec_nmsub({c("z","z2")}, u1);',f'vf4 t0 = vec_madd({c("z","q2")}, u0);']
        P=[(0,1,2),(2,1,0),(1,0,2),(1,2,0),(0,2,1),(2,0,1)]
        i,j=R(P),R(P); ts=[a[k] for k in i]+[b[k] for k in j]
    pre=R([['q','q2','w','y','z','y2','z2','one'],['q','q2','y','z','y2','z2','w','one'],['q','q2','y','y2','z','z2','w','one'],['q','y','z','w','q2','y2','z2','one'],['q','w','q2','y','z','y2','z2','one'],['q','q2','one','y','w','z','y2','z2'],['q','y','z','q2','y2','z2','w','one']])
    mk=R([0,1,2,3])
    M8,M2='mx','mz'
    ms='vu4 mx = g_masks[8]; vu4 mz = g_masks[2];' if R([0,1]) else 'vu4 mz = g_masks[2]; vu4 mx = g_masks[8];'
    if mk==3: M8,M2,ms='g_masks[8]','g_masks[2]',''
    s8=[f'vec_sel(t0, t1, {M8})',f'vec_sel(t1, t2, {M8})',f'vec_sel(t2, t0, {M8})']
    last=['t2','t0','t1']
    oi=R([0,1,2]); O=lambda i:['(&o->c0)[%d].v'%i,'o->c%d.v'%i,'(&o->c0)[%d]'%i][oi]
    ref=R([0,1,2]); rs='' if ref==0 else 'st' if ref==1 else 'sc'
    t+='static inline void st(hk_col& o, const vf4& v) { o.v = v; }\nstatic inline void sc(hk_col* o, vf4 v) { o->v = v; }\n'
    f=R(range(5)); P=[(0,1,2),(2,1,0),(1,0,2),(1,2,0),(0,2,1),(2,0,1)]
    i1,i2,i3=R(P),R(P),R(P)
    if oi==2:
        O=lambda i:'(&o->c0)[%d].v'%i
    if f==0: s=' '.join(f'vf4 r{i} = {s8[i]};' for i in i1)+' '+' '.join(f'vf4 s{i} = vec_sel(r{i}, {last[i]}, {M2});' for i in i2)+' '+' '.join(f'{O(i)} = s{i};' for i in i3)
    elif f==1: s=' '.join(f'vf4 r{i} = {s8[i]};' for i in i1)+' '+' '.join(f'{O(i)} = vec_sel(r{i}, {last[i]}, {M2});' for i in i2)
    elif f==2: s=' '.join(f'{O(i)} = vec_sel({s8[i]}, {last[i]}, {M2});' for i in i1)
    elif f==3:
        t+='static inline void sel(vf4* o, vf4 a, vf4 b, vu4 m) { *o = vec_sel(a, b, m); }\n'
        s=' '.join(f'vf4 r{i}; sel(&r{i}, {s8[i][8:-len(M8)-3]}, {M8});' for i in i1)+' '+' '.join(f'sel(&{O(i)}, r{i}, {last[i]}, {M2});' for i in i2)
    else: s=' '.join(f'vf4 r{i} = {s8[i]};' for i in i1)+' '+' '.join(f'r{i} = vec_sel(r{i}, {last[i]}, {M2});' for i in i2)+' '+' '.join(f'{O(i)} = r{i};' for i in i3)
    pre=[st[k] for k in pre]
    if ref:
        import re
        s=re.sub(r'(\(&o->c0\)\[\d\]|o->c\d)\.v = ([^;]*);',lambda m:f"{rs}({'&' if ref==2 else ''}{m[1]}, {m[2]});",s)
    if mk==0: body=pre+ts+[ms,s]
    elif mk==1: body=[ms]+pre+ts+[s]
    else: body=pre+[ms]+ts+[s]
    w=R([0,1]); ot=R(['hk_mat3*','hk_mat3&']); b=' '.join(x for x in body if x)
    if '&' in ot: b=b.replace('o->','o.')
    h=f'{ot} o, const hk_col& p'
    if w: return t+f'static inline void set({h}) {{ {b} }}\nextern "C" void fn_00c8945c({h}) {{ set(o, p); }}\n'
    return t+f'extern "C" void fn_00c8945c({h}) {{ {b} }}\n'
