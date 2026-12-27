exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
ST='struct St { u32 m_0; int m_4; u32 m_8; u32 m_12; int m_16; int m_20; int m_24; };\n'
MC='#define ER(x) { s->m_24 = x; return 0; }\n'
A1='if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) '
def W(n,R,k='',e2=''):
    L='s->m_8 - s->m_12 >= %s'%n
    if n==1: I='{ %s }'%R
    else: I='{ if (%s) { %s } ER(8) }'%(L,R)
    I2=I if n==1 else '{ if (%s) { %s } else ER(8) }'%(L,R)
    c='s->m_12'+k
    o=[]
    for J in (I,I2): o+=[A1+'if (s->m_8 <= s->m_12) ER(2) if (%s) %s ER(2)'%(c,J),A1+'if (s->m_8 <= s->m_12) ER(2) if (%s) %s else ER(2)'%(c,J),A1+'if (s->m_8 > s->m_12) { if (%s) %s ER(2) } ER(2)'%(c,J)]
    return o
for a,fa,fb,t,n in (('00a4163c','fn_00a40210','fn_00a40248','int',4),('00a4176c','fn_00a40158','fn_00a4017c','s16',2),('00a4189c','fn_00a400d0','fn_00a400ec','s8',1)):
 O=[]
 X='extern "C" { int %s(void*, int); int %s(const void*, void*); }\n'%(fa,fb)
 T='s->m_12 += %d; return 1;'%n
 a1='A((void*)s->m_12, *v)'; b1='B((void*)s->m_12, v)'
 for R in ('int r = -1; if (s->m_16 == 1) r = %s; else if (s->m_16 == 2) r = %s; if (r) ER(0) '%(a1,b1)+T,'int r = -1; switch (s->m_16) { case 1: r = %s; break; case 2: r = %s; break; } if (r) ER(0) '%(a1,b1)+T,'int r = -1; switch (s->m_16) { case 2: r = %s; break; case 1: r = %s; break; } if (r) ER(0) '%(b1,a1)+T,'int r = -1; if (s->m_16 != 1) { if (s->m_16 == 2) r = %s; } else r = %s; if (r) ER(0) '%(b1,a1)+T,'int r; if (s->m_16 == 1) r = %s; else if (s->m_16 == 2) r = %s; else r = -1; if (r == 0) { '%(a1,b1)+T+' } ER(0)','if (s->m_16 == 1 ? %s : s->m_16 == 2 ? %s : -1) ER(0) '%(a1,b1)+T):
   for b in W(n,R): O.append((ST+MC+X,b.replace('A(',fa+'(').replace('B(',fb+'(')))
 go(a,'St* s, %s* v'%t,'P2StP'+{'int':'i','s16':'s','s8':'a'}[t],O,'u32')
M='extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }\n'
O=[]
for ty in ('(void*)s->m_12',):
 for e in ('s->m_12 += n;','s->m_12 = s->m_12 + n;'):
  R='if (s->m_16 == 1) fn_00bc8580((void*)s->m_12, d, n); else if (s->m_16 == 2) fn_00bc8580(d, (void*)s->m_12, n); %s return 1;'%e
  O+=[(ST.replace('u32 m_12','char* m_12').replace('u32 m_8','char* m_8')*x+ST*(1-x)+MC+M,b) for k in (' && d','') for b in W('n',R,k)+[z.replace('if (s->m_8 - s->m_12','if (!d) ER(2) if (s->m_8 - s->m_12') for z in W('n',R)] for x in (0,1)]
O=[(h,b.replace('>= n','>= n').replace('s->m_8 - s->m_12','(u32)(s->m_8 - s->m_12)')) for h,b in O]
go('00a41278','St* s, void* d, u32 n','P2StPvj',O,'u32')
O=[]
R='if (s->m_16 == 1) fn_00bc80a0((void*)s->m_12, 0, n); s->m_12 += n; return 1;'
for x in (0,1): O+=[(ST.replace('u32 m_12','char* m_12').replace('u32 m_8','char* m_8')*x+ST*(1-x)+MC+M,b.replace('s->m_8 - s->m_12','(u32)(s->m_8 - s->m_12)')) for b in W('n',R)]
go('00a413ac','St* s, u32 n','P2Stj',O,'u32')
QQ='struct Qq { u32 m_0, m_4, m_8, m_12; void* m_16; int m_20, m_24; };\n'
U=lambda n,a: stub('u32','stub_'+n,a)
QH=QQ+U('00a3be08','Qq*, u32*')+U('00a3c0fc','void*, u32, u32')+U('00a3bde0','Qq*')+U('00a3c25c','u32, void*, u32')
O=[]
for x in ('(u32)q, p','q, p'):
 for z in ('q->m_4 = 0; q->m_0 = 0;','q->m_0 = 0; q->m_4 = 0;','q->m_0 = q->m_4 = 0;','q->m_4 = q->m_0 = 0;'):
  h=QH if '32)' in x else QH.replace('u32 stub_00a3c25c(u32','u32 stub_00a3c25c(Qq*').replace('u32, void*, u32','Qq*, void*, u32')
  O.append((h,'if (!q) return 2; u32 a = 0; if (m == 0) { if (q->m_24) return 2; } else if (!p) return 2; if (!q->m_0) return 0; u32 r = stub_00a3be08(q, &a); if (r) return r; if (!a) { %s return r; } if (m != 1) return r; u32 e = stub_00a3c0fc(p, (u32)q, a); r = e; if (e == 0) { e = stub_00a3bde0(q); r = e; if (e == 0) r = stub_00a3c25c(%s, a); } return r;'%(z,x)))
go('00a3c3fc','Qq* q, int m, void* p','P2QqiPv',O,'u32')
