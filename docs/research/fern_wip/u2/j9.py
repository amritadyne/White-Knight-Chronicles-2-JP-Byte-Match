src=open(__import__('os').environ['S']+'/u2/j8.py').read(); exec(src.split("CNu=")[0])
import itertools,random
random.seed(5)
A='fn_00a401d8(p + 3, &y); fn_00a401d8(p + 5, &z); fn_00a401d8(p + 7, &w); '
C='if (c->m_96) { a.a = y; a.b = z; a.c = w; u32 id = c->m_0; c->m_96(c->m_68, x, &a, 1); if (!stub_00a49414(id)) r = 52003; } '
O=[(CN+R8,v+'u8 t = *p; p++; fn_00a401d8(p, &x); p += 2; switch (t) { case 0: fn_00a402dc(p, &l); return 0; case 1: { u32 r = 0; %s %s return r; } } return 2;'%(A.replace('p + 3','p').replace('p + 5','p + 2').replace('p + 7','p + 4'),C)) for v in ('u16 x; u16 y; u16 z; u16 w; u32 l; Ad a;','u16 x; u16 w; u16 z; u16 y; u32 l; Ad a;')]
O+=[(h,b.replace('return 0; case 1: { u32 r = 0;','return 0; case 1: { u32 r = 0;')) for h,b in O]
go('00a496e8','Cn* c, int, const u8* p','P2CniPKh',O,'u32',900)
RQ='struct Rq { u8 m_0; char z[6]; u8 m_7; char y[3]; u8 m_11; char x[3]; u8 m_15; u16 m_16; %s m_20; };\n'
O=[]
ps=[['m.a = p->m_20;','m.b = p->m_16;','m.c = b;','m.d = 6;','m.tot = p->m_16 + 6;','m.cnt = 2;'],['m.c = b;','m.d = 6;','m.a = p->m_20;','m.b = p->m_16;','m.tot = p->m_16 + 6;','m.cnt = 2;'],['m.cnt = 2;','m.a = p->m_20;','m.b = p->m_16;','m.c = b;','m.d = 6;','m.tot = p->m_16 + 6;']]
TY=[(a,b,c,h) for a in ('const void*','u32','char*') for b in ('u32','int') for c in ('u8*','void*') for h in ('void*','int','struct Ty*')]
def mv(a,b,c,h): return CN.replace('void* m_120','%s m_120'%h).replace('(*m_152)(void*','(*m_152)(%s'%h.replace('struct ',''))+R8+LK+'struct Ms { %s a; %s b; %s c; %s d; int z[12]; %s tot; %s cnt; };\n'%(a,b,c,b,b,b)
for t in TY:
 for q in ps:
  O.append(((('struct Ty; ' if 'Ty' in t[3] else '')+mv(*t)).replace('struct Ty* m','Ty* m').replace('(*m_152)(void*','(*m_152)(%s'%t[3].replace('struct ',''))+RQ%t[0],'u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { u8 b[6]; Ms m; fn_00a40114(b, p->m_0); fn_00a40114(b + 1, p->m_7); fn_00a40114(b + 2, p->m_11); fn_00a40114(b + 3, p->m_15); fn_00a401b4(b + 4, p->m_16); %s r = c->m_152(c->m_120, 49, 0xffff, &m, 64); } stub_00a4a448(); return r;'%' '.join(q)))
go('00a4aa48','u32 h, const Rq* p','jPK2Rq',O,'u32',700)
