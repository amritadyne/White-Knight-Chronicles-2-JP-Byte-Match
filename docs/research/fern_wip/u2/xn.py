t=open(__import__('os').environ['S']+'/u2/xm.py').read(); exec(open(S+'/u2/base7.py').read() if 0 else t[:t.index("SM='struct")])
t=open(S+'/u2/xm.py').read()
exec(t[t.index("S2='struct"):t.index("H=SY+S2")]); H=SY+S2.replace("u8 m_16, m_17","s8 m_16; u8 m_17")
import itertools
O=[]
for ct in ('void*','const Sn*','int','const void*','char*'):
  h=H.replace('s8 m_16','s8 m_16').replace('Sn* fn_00a9c84c',ct+' fn_00a9c84c')
  for b in ('switch (s->m_16) { case 0: return fn_00a95be4(s->m_18, s->m_20, s->m_544, 1, s->m_17); case 3: return (double)s->m_544 / (double)s->m_24; }',):
    b=b
    O.append((h,'Sn* s = (Sn*)fn_00a9c84c(id, "GetPlayCurTime"); if (!s) return 0.0f; %s return 0.0f;'%b))
    O.append((h,'%s p = fn_00a9c84c(id, "GetPlayCurTime"); if (!p) return 0.0f; Sn* s = (Sn*)p; %s return 0.0f;'%(ct,b)))
G('00a9f65c','int id','i',[(h.replace('u8 m_16, m_17','s8 m_16; u8 m_17'),b) for h,b in O],'float')
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
for a,f in (('00a93794','le(w->m_8)'),('00a937e4','le(w->m_12) & 0x7fffffff')):
 O=[]
 for ct in ('void*','const Wv*','int','const void*','u32'):
  h=LE+'struct Wv { u32 a, b, m_8, m_12; }; '
  for st in ('static ','ext'):
   hh=h+(stub(ct,'stub_00a9360c','const void*') if st=='static ' else 'extern "C" %s stub_00a9360c(const void*);\n'%ct)
   O.append((hh,'const Wv* w = (const Wv*)stub_00a9360c(p); if (!w) return -1; return %s;'%f))
   O.append((hh,'%s q = stub_00a9360c(p); if (!q) return -1; const Wv* w = (const Wv*)q; return %s;'%(ct,f)))
   O.append((hh,'%s q = stub_00a9360c(p); int r = -1; if (q) { const Wv* w = (const Wv*)q; r = %s; } return r;'%(ct,f)))
 G(a,'const void* p','PKv',O,'int')
exec(t[t.index("H=DL+'struct Sn { char z[60]; char m_60[304]"):])
