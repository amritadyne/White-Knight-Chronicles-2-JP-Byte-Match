from gg import *
s=open(S+'/m283.body').read()
q=[l for l in s.split('\n') if l.startswith('Q3=')][-1]
i=q.index('if (@{th}) {'); j=q.index('@{st}')
q=q[:i]+'@{cp} } '+q[j:]; print(q)
i=s.index("for _a,_y in (('00f3ac88'"); y=s[i:].split('\n')[:2]
y[1]=re.sub(r",th=\[.*?\]","",y[1].rstrip())
y[1]=opt(y[1],'cp',['if (tl <= hd) { const int e = cap - hd; fn_00c86d2c(q, d + hd, e * 4); fn_00c86d2c(q + e, d, tl * 4); } else { fn_00c86d2c(q, d + hd, n * 4); }','const int t = tl; const int h = hd; if (t <= h) { const int e = (cap - h) * 4; fn_00c86d2c(q, d + h, e); fn_00c86d2c((char*)q + e, d, t * 4); } else { fn_00c86d2c(q, d + h, n * 4); }','const int t = tl; if (t <= hd) { const int e = cap - hd; fn_00c86d2c(q, d + hd, e * 4); fn_00c86d2c(q + e, d, t * 4); } else { fn_00c86d2c(q, d + hd, n * 4); }'])
print('\n'.join(y))
x=g('00dba9b0'); x=opt(x,'c1',['const Cv* t = b.m_0; hkV tr[3];','const Cv* t = b.m_0; hkV tr[3]; const Cv* s = a.m_0;']); 
x=opt(x,'c2',['const Cv* s = a.m_0; const hkV& ps = a.m_8->col(3); Rs r;','const hkV& ps = a.m_8->col(3); Rs r;','const hkV& ps = a.m_8->col(3); const Cv* s = a.m_0; Rs r;','const hkV& ps = a.m_8->col(3); Rs r; const Cv* s = a.m_0;'])
x=opt(x,'r',['return 1 + (e != 0);','return e != 0 ? 2 : 1;','return (e != 0) + 1;','return 2 - (e == 0);']); x=opt(x,'o',['const V4 nn = r.n.q; o->p.q = vec_madd(nn, spl(t->m_16 - r.d), ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = r.d - sum;','const V4 k0 = spl(t->m_16 - r.d); const V4 nn = r.n.q; o->p.q = vec_madd(nn, k0, ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = r.d - sum;'])
print(x)
