exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
ST='struct St { u32 m_0; int m_4; u32 m_8; u32 m_12; int m_16; int m_20; int m_24; };\n'
MC='#define ER(x) { s->m_24 = x; return 0; }\n'
A0='if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= s->m_12) ER(2) '
def W(n,R,d=''):
    L='s->m_8 - s->m_12 < %s'%n
    return [A0+'if (s->m_12) { if (%s) ER(8) %s } ER(2)'%(L,R), A0+'if (s->m_12) { if (%s) ER(8) %s } else ER(2)'%(L,R), A0+'if (!s->m_12) ER(2) else if (%s) ER(8) else { %s }'%(L,R),
      'if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= s->m_12 || !s->m_12) ER(2) if (%s) ER(8) %s'%(L,R),
      'if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 > s->m_12 && s->m_12) { if (%s) ER(8) %s } ER(2)'%(L,R)]
def fx(b,n): return b if n>1 else re.sub(r'if \(s->m_8 - s->m_12 < 1\) ER\(8\) (else )?','',b)
import re
for a,fa,fb,t,n in (('00a4163c','fn_00a40210','fn_00a40248','int',4),('00a4176c','fn_00a40158','fn_00a4017c','s16',2),('00a4189c','fn_00a400d0','fn_00a400ec','s8',1)):
 O=[]
 for rr in ('int','u8') if n==1 else ('int',):
  X='extern "C" { %s %s(void*, int); %s %s(const void*, void*); }\n'%(rr,fa,rr,fb)
  T='s->m_12 += %d; return 1;'%n
  for R in ('int r = -1; if (s->m_16 == 1) r = A((void*)s->m_12, *v); else if (s->m_16 == 2) r = B((void*)s->m_12, v); if (r) ER(0) '+T,'int r = -1; switch (s->m_16) { case 1: r = A((void*)s->m_12, *v); break; case 2: r = B((void*)s->m_12, v); break; } if (r) ER(0) '+T,'int r = -1; switch (s->m_16) { case 2: r = B((void*)s->m_12, v); break; case 1: r = A((void*)s->m_12, *v); break; } if (r) ER(0) '+T,'int r = -1; if (s->m_16 == 1) r = A((void*)s->m_12, *v); else if (s->m_16 == 2) r = B((void*)s->m_12, v); if (r == 0) { '+T+' } ER(0)'):
   for b in W(n,R): O.append((ST+MC+X,fx(b,n).replace('A(',fa+'(').replace('B(',fb+'(').replace('ER(','ER(')))
 go(a,'St* s, %s* v'%t,'P2StP'+{'int':'i','s16':'s','s8':'a'}[t],O,'u32')
M='extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }\n'
R='if (s->m_16 == 1) fn_00bc8580((void*)s->m_12, d, n); else if (s->m_16 == 2) fn_00bc8580(d, (void*)s->m_12, n); s->m_12 += n; return 1;'
R2='switch (s->m_16) { case 1: fn_00bc8580((void*)s->m_12, d, n); break; case 2: fn_00bc8580(d, (void*)s->m_12, n); break; } s->m_12 += n; return 1;'
O=[(ST+MC+M,b.replace(c0,c1)) for r in (R,R2) for b in W('n',r) for c0,c1 in (('if (s->m_12)','if (s->m_12 && d)'),('!s->m_12)','!s->m_12 || !d)'),('if (s->m_8 - s->m_12 < n)','if (!d) ER(2) if (s->m_8 - s->m_12 < n)'))]
go('00a41278','St* s, void* d, u32 n','P2StPvj',O,'u32')
R='if (s->m_16 == 1) fn_00bc80a0((void*)s->m_12, 0, n); s->m_12 += n; return 1;'
go('00a413ac','St* s, u32 n','P2Stj',[(ST+MC+M,b) for b in W('n',R)],'u32')
E0='static inline u32 ck() { return stub_00a4a400(); }\n'
CN3='struct Cn { u32 m_0; int z; int m_8; int z1[13]; u8 m_64; int y0[13]; void* m_120; int y3[5]; u32 (*m_144)(void*, int, u16, u8*, int, int); };\n'
H=stub('u32','stub_00a4a400','')+stub('void','stub_00a4a448','')+stub('Cn*','stub_00a4957c','u32')+'extern "C" void fn_00a401b4(u8*, u16);\n'
B='{ u8 b[3]; b[0] = w; fn_00a401b4(b + 1, v); r = c->m_144(c->m_120, 47, 0xffff, b, 3, 64); } stub_00a4a448(); '
O=[(CN3+H+E0+'static inline u32 im(u32 h, u16 v, u8 w) { u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) '+B+'return r; }\nstatic inline u32 i2(u32 h, u16 v, u8 w) { u32 r = stub_00a4a400(); if (r == 0) { r = 2; Cn* c = stub_00a4957c(h); if (c) '+B+'} return r; }\n',b) for b in ('if (w - 1 > 2) return 52000; return im(h, v, w);','u32 r = 52000; if (w - 1 <= 2) r = im(h, v, w); return r;','if (w - 1 > 2) return 52000; return i2(h, v, w);','u32 r = 52000; if (w - 1 <= 2) r = i2(h, v, w); return r;','u32 q = 52000; if (w - 1 <= 2) { q = ck(); if (q == 0) { u32 r = 2; Cn* c = stub_00a4957c(h); if (c) '+B+'q = r; } } return q;','u32 q = 52000; if (w - 1 <= 2) { u32 e = ck(); q = e; if (e == 0) { u32 r = 2; Cn* c = stub_00a4957c(h); if (c) '+B+'q = r; } } return q;')]
go('00a4a61c','u32 h, u16 v, u32 w','jtj',O,'u32')
QQ='struct Qq { u32 m_0, m_4, m_8, m_12; void* m_16; int m_20, m_24; };\n'
U=lambda n,a: stub('u32','stub_'+n,a)
QH=QQ+U('00a3be08','Qq*, u32*')+U('00a3c0fc','void*, Qq*, u32')+U('00a3bde0','Qq*')+U('00a3c25c','void*, Qq*, u32')
QH+='static inline u32 k1(void* p, Qq* q, u32 a) { return stub_00a3c0fc(p, q, a); }\nstatic inline u32 k2(Qq* q) { return stub_00a3bde0(q); }\nstatic inline u32 fl(void* p, Qq* q, u32& a) { u32 r = stub_00a3c0fc(p, q, a); if (r) return r; r = stub_00a3bde0(q); if (r) return r; return stub_00a3c25c(p, q, a); }\nstatic inline u32 f2(void* p, Qq* q, u32& a) { u32 r = k1(p, q, a); if (r == 0) { r = k2(q); if (r == 0) r = stub_00a3c25c(p, q, a); } return r; }\n'
I0='if (!q) return 2; u32 a = 0; if (m == 0) { if (q->m_24) return 2; } else if (!p) return 2; if (!q->m_0) return 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (!a) { q->m_0 = 0; q->m_4 = 0; return r; } if (m != 1) return r; '
O=[(QH,I0+t) for t in ('return fl(p, q, a);','r = fl(p, q, a); return r;','return f2(p, q, a);','u32 e = k1(p, q, a); if (e) return e; e = k2(q); if (e) return e; return stub_00a3c25c(p, q, a);','u32 e = k1(p, q, a); r = e; if (e == 0) { e = k2(q); r = e; if (e == 0) r = stub_00a3c25c(p, q, a); } return r;')]
O+=[(h,b.replace('q->m_0 = 0; q->m_4 = 0;','q->m_4 = 0; q->m_0 = 0;')) for h,b in O]
go('00a3c3fc','Qq* q, int m, void* p','P2QqiPv',O,'u32')
