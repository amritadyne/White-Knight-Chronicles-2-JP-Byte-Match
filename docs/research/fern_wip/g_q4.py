import re
def gen(R):
    t='#include "wkc2_vmath.h"\nextern vu4 g_masks[16];\n'
    t+='struct R3 { hk_col c0, c1, c2; inline hk_col& col(int i) { return (&c0)[i]; } };\n'
    C=['o->col(%d).v'%i for i in range(3)]
    q=R(['q','p.v'])
    I=R([0,1,2])
    st={}
    st['q2']='vec_add(%s, %s)'%(q,q)
    st['w']='vec_splat(%s, 3)'%q
    st['y']='vec_perm(%s, %s, VM_YZXW)'%(q,q); st['z']='vec_perm(%s, %s, VM_ZXYW)'%(q,q)
    st['y2']='vec_perm(q2, q2, VM_YZXW)'; st['z2']='vec_perm(q2, q2, VM_ZXYW)'
    cm=lambda a,b: R(['%s, %s'%(a,b),'%s, %s'%(b,a)])
    st['a0']='vec_madd(%s, VF4(0.0f))'%cm('y2','w'); st['a1']='vec_nmsub(%s, VF4(1.0f))'%cm('y','y2'); st['a2']='vec_madd(%s, VF4(0.0f))'%cm('y','q2')
    st['t0']='vec_madd(%s, a0)'%cm('z','q2'); st['t1']='vec_nmsub(%s, a1)'%cm('z','z2'); st['t2']='vec_nmsub(%s, a2)'%cm('z2','w')
    st['mx']='g_masks[8]'; st['mz']='g_masks[2]'
    st['r0']='vec_sel(t0, t1, mx)'; st['r1']='vec_sel(t1, t2, mx)'; st['r2']='vec_sel(t2, t0, mx)'
    st['s0']='vec_sel(r0, t2, mz)'; st['s1']='vec_sel(r1, t0, mz)'; st['s2']='vec_sel(r2, t1, mz)'
    same=R([0,1])                      # accumulate in place
    if same:
        for k in '012': st['t'+k]=st['t'+k]
    names=list(st); dep={k:[n for n in re.findall(r'\b\w+\b',v) if n in st] for k,v in st.items()}
    inl=set()
    for k in ('y','z','y2','z2','w','a0','a1','a2','r0','r1','r2','s0','s1','s2','mx','mz'):
        if R([0,0,1]): inl.add(k)
    def ex(k):
        return re.sub(r'\b\w+\b',lambda m: ex(m.group()) if m.group() in inl else m.group(),st[k])
    keep=[k for k in names if k not in inl]
    def deps(k): return set(n for n in re.findall(r'\b\w+\b',ex(k)) if n in st)
    out=[];done=set();left=keep[:]
    while left:
        av=[k for k in left if deps(k)<=done]
        i=R([0,0,0,1,1,2,3])
        k=av[i%len(av)]; left.remove(k); done.add(k)
        out.append('%s %s = %s;'%('vu4' if k in('mx','mz') else 'vf4',k,ex(k)))
    b='vf4 q = p.v; ' if q=='q' else ''
    b+=' '.join(out)
    p=R([(0,1,2),(0,2,1),(2,1,0),(1,2,0)])
    b+=' '+' '.join('%s = %s;'%(C[i],ex('s%d'%i) if 's%d'%i in inl else 's%d'%i) for i in p)
    if same:                              # t0 = ..; t0 = madd(.., t0)
        for k in '012':
            b=re.sub(r'\bvf4 t%s = '%k,'a%s = '%k,b) if 'a'+k not in inl else b
            if 'a'+k not in inl: b=re.sub(r'\bt%s\b'%k,'a'+k,b)
    if R([0,1]): return t+'extern "C" void fn_00c8945c(R3* o, const hk_col& p) { %s }\n'%b
    return t+'static inline void set(R3* o, const hk_col& p) { %s }\nextern "C" void fn_00c8945c(R3* o, const hk_col& p) { set(o, p); }\n'%b
