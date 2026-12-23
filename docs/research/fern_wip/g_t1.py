B=open('build/try/kb/b.cpp').read()
def gen(R):
    t=B
    d=R(['','vector float x, y;','vector float y, x;'])
    load=R(['x = a0->f_e0; y = a0->f_f0;','y = a0->f_f0; x = a0->f_e0;']) if d else ''
    e='vec_sub(x, y)' if d else R(['vec_sub(a0->f_e0, a0->f_f0)','sb(a0->f_e0, a0->f_f0)','sb2(a0->f_e0, a0->f_f0)','sb3(&a0->f_e0, &a0->f_f0)','(a0->f_e0 - a0->f_f0)'])
    r=R(['v0 = %s; return fn_00bc2f20(vec_extract(v0, 2), vec_extract(v0, 0));','v0 = %s; float b = vec_extract(v0, 0); float a = vec_extract(v0, 2); return fn_00bc2f20(a, b);','v0 = %s; float a = vec_extract(v0, 2); float b = vec_extract(v0, 0); return fn_00bc2f20(a, b);','v0 = %s; float r = fn_00bc2f20(vec_extract(v0, 2), vec_extract(v0, 0)); return r;','return ang(%s);','return ang2(%s);','v0 = %s; return ang2(v0);'])%e
    i=t.index('    v0 = vec_sub'); j=t.index('\n}',i)
    t=t[:i]+'    '+d+load+r+t[j:]
    t=t.replace('float fn_005363a8','static inline vec sb(const vec& a, const vec& b) { return vec_sub(a, b); }\nstatic inline vec sb2(vec a, vec b) { return vec_sub(a, b); }\nstatic inline vec sb3(const vec* a, const vec* b) { return vec_sub(*a, *b); }\nstatic inline float ang(vec v) { return fn_00bc2f20(vec_extract(v, 2), vec_extract(v, 0)); }\nstatic inline float ang2(const vec& v) { return fn_00bc2f20(vec_extract(v, 2), vec_extract(v, 0)); }\nfloat fn_005363a8',1)
    if R([0,1]): t=t.replace('(unk_005363a8_a0* a0)','(const unk_005363a8_a0* a0)')
    if R([0,1]): t=t.replace('struct unk_005363a8_a0 {','struct __attribute__((aligned(16))) unk_005363a8_a0 {')
    return t
