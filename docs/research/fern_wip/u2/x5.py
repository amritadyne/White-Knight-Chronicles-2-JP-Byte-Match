exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
H=LE+'struct Wx { u32 m_0; };\n'
H=LE+'struct Wx { u32 m_0; Wx& g(); Wx* h(); };\n'
for q,m in (('Wx&','R2Wx'),('const Wx&','RK2Wx')):
  E('00a9360c',q+' p',m,['if (!&p) return *(Wx*)0; if (le(p.m_0) != 0x44584753) return *(Wx*)0; return p;','if (!&p || le(p.m_0) != 0x44584753) return *(Wx*)0; return p;','if (&p && le(p.m_0) == 0x44584753) return p; return *(Wx*)0;'],q)
import bat
v=[]
for r,n,x in (('Wx&','g','*(Wx*)0 *this'),('Wx*','h','0 this')):
  z,s=x.rsplit(' ',1)
  for b in ('if (!this) return %s; if (le(m_0) != 0x44584753) return %s; return %s;'%(z,z,s),'if (this && le(m_0) == 0x44584753) return %s; return %s;'%(s,z)):
    v.append('#include "wkc2.h"\n'+H+'%s Wx::%s() { %s }\n// as ._ZN2Wx1%sEv 00a9360c\n'%(r,n,b,n))
sc,D=bat.score('00a9360c',v); print('==this',sc)
if 0 in sc: open(S+'/gm/u2_00a9360c.cpp','w').write(v[sc.index(0)])
H=LE+'struct Wv { u32 a, b, m_8; }; '
H0=H
O=['int r = -1; Wv* w = stub_00a9360c(p); if (w) r = le(w->m_8); return r;','int r; Wv* w = stub_00a9360c(p); if (!w) r = -1; else r = le(w->m_8); return r;','Wv* w = stub_00a9360c(p); return w ? (int)le(w->m_8) : -1;','Wv* w = stub_00a9360c(p); int r = -1; if (w) r = le(w->m_8); return r;','int r = -1; if (Wv* w = stub_00a9360c(p)) { r = le(w->m_8); } return r;']
for st in ('Wv*','const Wv*'):
  H=H0+stub(st,'stub_00a9360c','void*'); E('00a93794','void* p','Pv',[o.replace('Wv* w',st+' w') for o in O],'int'); E('00a93794','void* p','Pv',[o.replace('Wv* w',st+' w') for o in O],'long long')

H=open(S+'/keep/hj_00a949cc.cpp').read(); H=H[H.index('\n')+1:H.index('int f(')]
O=[]
P0='Rs* r = stub_00a93b0c(id, n); '
for a in ('if (!r) return 0; if (!r->m_60) return 0;','if (!r || !r->m_60) return 0;'):
 for b in ('E8* e = r->m_60->v; int c = 0; int i;','E8* e = r->m_60->v; int c = 0; int i; int m = r->m_64;','int m = r->m_64; E8* e = r->m_60->v; int c = 0; int i;','E8* e; int c, i; e = r->m_60->v; c = 0;','E8* e = r->m_60->v; int i, c = 0; char** q = o;'):
  for g in ('for (i = 0; i < r->m_64; i++, e++) {','for (i = r->m_64; i > 0; i--, e++) {'):
   if 'int m' in b: g=g.replace('r->m_64','m')
   for d in ('if (o) o[c] = r->m_20 + le(e->m_4); c++;','if (o) *o = r->m_20 + le(e->m_4); o++; c++;','if (o) o[c] = r->m_20 + le(e->m_4); c++;'.replace('r->m_20','b')):
    O.append(P0+a+(' char* b = r->m_20; ' if ' = b ' in d else ' ')+b+' '+g+' if ((bit >> ((e->m_0 >> 4) & 15)) & 1) { '+d+' } } return c;')
E('00a949cc','int id, char** o, int bit, const char* n','iPPciPKc',O,'int')
O=[x.replace('if (!r) return 0; if (!r->m_60) return 0;','int c = 0; if (!r) return 0; if (!r->m_60) return 0;').replace('if (!r || !r->m_60) return 0;','int c = 0; if (r && r->m_60) {').replace('int i, c = 0','int i').replace('int c, i;','int i;').replace(' c = 0;',' ',1) if 0 else x for x in O]
for a,nm,f,cnt in (('00a96f20','FindConf','m_104','m_108'),('00a96fd8','FindBusParam','m_96','m_100')):
  H=open(S+'/keep/hj_%s.cpp'%a).read(); H=H[H.index('\n')+1:H.index('const char* f(')]
  O=[]
  for tl in ('u32 v = e->m_8; int b = (int)r->m_20; int o = le(v); if (v == 0) return ""; return (const char*)(o + b);','u32 v = e->m_8; char* b = r->m_20; u32 o = le(v); if (v == 0) return ""; return (const char*)(o + (u32)b);','return e->m_8 ? &r->m_20[le(e->m_8)] : "";','return e->m_8 ? (char*)(le(e->m_8) + (u32)r->m_20) : "";','u32 v = e->m_8; u32 o = le(v); u32 b = (u32)r->m_20; if (v == 0) return ""; return (const char*)(o + b);','u32 v = e->m_8; int o = le(v); char* b = r->m_20; if (v == 0) return ""; return &b[o];'):
   O.append('Rs* r = stub_00a93b0c(id, "%s"); if (!r) return 0; if (!r->%s || k < 0 || k > r->%s - 1) return 0; E5* e = &r->%s->v[k]; %s'%(nm,f,cnt,f,tl))
  E(a,'int id, int k','ii',O,'const char*')
