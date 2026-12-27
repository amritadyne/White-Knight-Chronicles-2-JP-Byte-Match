from gg import *
x=opt(g('00e3fe98'),'pb',['Ia& a = w->m_52; a.pb(s);']); x=opt(x,'rm',['Ia& b = w->m_40; b[s->m_32] = b[b.n - 1]; b[s->m_32]->m_32 = s->m_32; b.n--;']).replace('s->m_32 = w->m_52.n - 1;','s->m_32 = a.n - 1;'); print(x)
AL=['FL3* q = &f[k]; void* p = q->h; if (p) { q->n--; q->h = ((Fn*)p)->nx; } else p = sl(k, s); return p;','FL3* q = &f[k]; Fn* p = q->h; if (p) { q->n--; q->h = p->nx; } else p = (Fn*)sl(k, s); return p;','FL3* q = &f[k]; void* r = q->h; if (!r) { r = sl(k, s); } else { q->n--; q->h = ((Fn*)r)->nx; } return r;','void* r; FL3* q = &f[k]; Fn* p = q->h; if (p) { q->n--; q->h = p->nx; r = p; } else { void* t = sl(k, s); r = t; } return r;']
t=open(S+'/m282.body').read(); t=t[t.index("for _a,_n in (('00e525f0'"):].split('\n')[:2]
t[1]=opt(t[1].rstrip(),'al',AL); print('\n'.join(t))
s=open(S+'/m273.body').read()
q=[l for l in s.split('\n') if l.startswith('Q3=')][0]
i=q.index('{ FL3& l = f[k];'); j=q.index(' void* sl(int k'); q=q[:i]+'{ @{al} }'+q[j:]
print(q); i=s.index("for _a,_y in (('00f3ac88'"); y=s[i:].split('\n')[:2]
y[1]=y[1].rstrip()[:-1]+",al=%r)"%(AL[:3]); y[1]=re.sub(r",po=\[.*?\](?=,ct)","",y[1]); print('\n'.join(y))
x=g('00de5b18')
x=opt(x,'mo',['vmn(o.m_0, o.m_0, a.m_0); vmx(o.m_16, o.m_16, a.m_16);']); x=opt(x,'ar',['m_68[0]->ga(t, f, o); for (int i = 1; i < m_68.n; i++) { Ab a; m_68[i]->ga(t, f, a); @{mo} }','const Ar& r = m_68; r[0]->ga(t, f, o); for (int i = 1; i < r.n; i++) { Ab a; r[i]->ga(t, f, a); @{mo} }'])
E0='V4 ez = vec_madd(vec_splat(h.q, 2), t.col(2).q, z4()); V4 ex = vec_madd(vec_splat(h.q, 0), t.c0.q, z4()); V4 ey = vec_madd(vec_splat(h.q, 1), t.col(1).q, z4()); '
E1='V4 ex = vec_madd(vec_splat(h.q, 0), t.c0.q, z4()); V4 ey = vec_madd(vec_splat(h.q, 1), t.col(1).q, z4()); V4 ez = vec_madd(vec_splat(h.q, 2), t.col(2).q, z4()); '
AB='ex = ab(ex); ey = ab(ey); ez = ab(ez); V4 e = @{se}; '
PP='V4 p = vec_madd(vec_splat(c.q, 0), t.c0.q, t.c3.q); p = vec_madd(vec_splat(c.q, 1), t.col(1).q, p); p = vec_madd(vec_splat(c.q, 2), t.col(2).q, p); '
O=['o.m_0.q = vec_add(vec_sub(z4(), e), p); o.m_16.q = vec_add(e, p);','o.m_16.q = vec_add(e, p); o.m_0.q = vec_add(vec_sub(z4(), e), p);']
x=opt(x,'cb',[e+a+PP+o for e in (E0,E1) for o in O for a in (AB,)]+[PP+e+AB+o for e in (E0,E1) for o in O])
for k in ('q0','q1','q2','q3'): x=re.sub(r",%s=\[[^\]]*\]"%k,'',x)
print(x[:-1]+",se=['vec_add(vec_add(ex, ey), vec_add(ez, spl(r)))','vec_add(vec_add(ez, spl(r)), vec_add(ex, ey))','vec_add(vec_add(vec_add(ex, ey), ez), spl(r))'])")
x=g('00dba9b0'); x=opt(x,'o',['const V4 k0 = spl(t->m_16 - r.d); o->p.q = vec_madd(r.n.q, k0, ps.q); hkV* on = &o->n; *on = r.n; ((float*)on)[3] = r.d - sum;','hkV& on = o->n; on = r.n; o->p.q = vec_madd(r.n.q, spl(t->m_16 - r.d), ps.q); ((float*)&on)[3] = r.d - sum;','const V4 nn = r.n.q; o->p.q = vec_madd(nn, spl(t->m_16 - r.d), ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = r.d - sum;'])
print(x)
