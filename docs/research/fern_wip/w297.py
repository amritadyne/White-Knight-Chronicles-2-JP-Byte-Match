from gg import *
s=open(S+'/m296.body').read()
i=s.index("_df="); t=s[i:].split('\n')[:2]; print('\n'.join(t))
x=g('00fd1408')
x=opt(x,'iif',['q.q = h; if (u < 0.5f) q.q = lp(va, h, u + u); else q.q = lp(h, vb, u + u - 1.0f);','if (u < 0.5f) q.q = lp(va, h, u + u); else q.q = lp(h, vb, u + u - 1.0f);'])
x=x.replace('V4 s = vec_add(M->m_32.q, M->m_48.q);','@{va} V4 s = vec_add(va, vb);').replace('@{iif}','const V4 h = vec_madd(s, spl(e), z4()); @{iif}')
x=opt(x,'ab',['V4 a, V4 b']); x=opt(x,'ee',['e = e * (e * (e * (d * -0.5f)) + 1.5f);'])
x=opt(x,'t',['const float u = (t - ((float*)&M->m_0)[3]) * ((float*)&M->m_16)[3];'])
x=opt(x,'r',["@{O}col(3).q = lp(M->m_0.q, M->m_16.q, u); rt(@{x1}, @{x2});"])
x=x.replace('\nvoid f(',' static inline void rt(@{y1}, @{y2}) { V4 c = vec_madd(vec_splat(v->q, 0), t->c0.q, z4()); c = vec_madd(vec_splat(v->q, 1), t->col(1).q, c); c = vec_madd(vec_splat(v->q, 2), t->col(2).q, c); hkV* w = &t->c3; w->q = vec_sub(w->q, c); }\nvoid f(')
x=x[:-1]+",x1=['o'],x2=['(const hkV*)(mm + 64)','&M->m_64'],y1=['Tf* t'],y2=['const hkV* v'],va=['const V4 va = M->m_32.q, vb = M->m_48.q;'])"
print(x)
