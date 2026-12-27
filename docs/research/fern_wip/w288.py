from gg import *
x=g('00dba9b0')
x=opt(x,'o',['const float ds = r.d; const float w = ds - sum; const V4 nn = r.n.q; o->p.q = vec_madd(nn, spl(t->m_16 - ds), ps.q); hkV& on = o->n; on.q = nn; ((float*)&on)[3] = w;'])
x=x.replace('u32 rs = 0; if','@{rd} if').replace('return rs; }','@{rr} }')
x=opt(x,'r',['rs = 1 + (e != 0);','rs = (e != 0) ? 2 : 1;','rs = 1; if (e) rs = 2;','rs = 1; if (e) rs++;'])
x=x[:-1]+",rd=['u32 rs = 0;','int rs = 0;','enum { A0, A1, A2 }; u32 rs = A0;'],rr=['return rs;'])"
print(x)
