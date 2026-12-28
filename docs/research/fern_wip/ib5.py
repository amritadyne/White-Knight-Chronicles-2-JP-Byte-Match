from ib4 import *
b=t2.replace('struct FV { float x[4], y[4], z[4]; } __attribute__((aligned(16)));','struct hq { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } float& at(int i) { return ((float*)this)[i]; } }; struct FV { hq v[3]; };')
def lpf(o,ix,p):
  g={0:'{o}[i / 4].v[{k}](i & 3) = {p}[{k}];',1:'{o}[i / 4].v[{k}].at(i & 3) = {p}[{k}];',2:'{o}[i / 4].v[{k}](i % 4) = {p}[{k}];',3:'{o}[i >> 2].v[{k}](i & 3) = {p}[{k}];'}[ix]
  s=' '.join(g.format(o=o,k=k,p=p) for k in range(3))
  return s
def body(o,ix,lf,vv):
  s='const int pn = (n + 3) & ~3; %s.ss(pn / 4); const float* v = p; int i%s'%(o,(' = 0; for (;' if vv else '; for (i = 0;'))+' i < n; i++) { '+lpf(o,ix,'v')+' v = (const float*)((const char*)v + st); }\n '
  return s+('v = (const float*)((const char*)v - st); for (; i < pn; i++) { %s }'%lpf(o,ix,'v') if lf==0 else 'const float* const l = (const float*)((const char*)v - st); for (; i < pn; i++) { %s }'%lpf(o,ix,'l') if lf==1 else 'const float* const l = (const float*)((const char*)p + st * (n - 1)); for (; i < pn; i++) { %s }'%lpf(o,ix,'l'))
def ctor(kind,o,ix,lf,vv):
  C2='struct Cx : Sh { float m_16; hkV m_32, m_48; Ar<FV> m_64; int m_76; Ar<hkV> m_80; void* m_92; Cx(%s v, const Ar<hkV>& pl, float r); %s };'
  a=b.index('struct Cx : Sh'); e=b.index('\n// as'); B=body(o,ix,lf,vv)
  tl=' Aa a; gab(%s, %s, %s, a); m_32.q = mul_(g_h, vec_sub(a.b.q, a.a.q)); m_48.q = mul_(g_h, vec_add(a.a.q, a.b.q)); }'
  hd='Cx::Cx(%s v, const Ar<hkV>& pl, float r) : Sh(6), m_16(r) { m_92 = 0; m_80 = pl; '
  ty='const Sv&' if kind!='val' else 'Sv'
  if kind=='loc': x=C2%(ty,'')+'\n'+hd%ty+'const int n = v.m_4; const float* const p = v.m_0; const int st = v.m_8; m_76 = n; '+(' Ar<FV>& o = m_64; ' if o=='o' else '')+B+tl%('p','n','st')
  if kind=='sv': x=C2%(ty,'void cv(const Sv s, Aa& a) { const float* const p = s.m_0; const int n = s.m_4, st = s.m_8; m_76 = n; '+(' Ar<FV>& o = m_64; ' if o=='o' else '')+B+' gab(p, n, st, a); }')+'\n'+hd%ty+' Aa a; cv(v, a);'+tl.split('a);',1)[1]
  if kind=='fn': x=C2%(ty,'static void cvs(const float* p, int st, int n, Ar<FV>& o) { '+body('o',ix,lf,vv)+' }')+'\n'+hd%ty+'const int n = v.m_4; const float* const p = v.m_0; const int st = v.m_8; m_76 = n; cvs(p, st, n, m_64); '+tl%('p','n','st')
  if kind=='val': x=C2%('const Sv&','static void cvs(const float* p, int st, int n, Ar<FV>& o) { '+body('o',ix,lf,vv)+' }')+'\n'+hd%'const Sv&'+'const Sv w = v; m_76 = w.m_4; cvs(w.m_0, w.m_8, w.m_4, m_64); '+tl%('w.m_0','w.m_4','w.m_8')
  return b[:a]+x+b[e:]
if __name__=='__main__':
  init('00d8ff90',b); J=[]
  for k in ('loc','sv','fn','val'):
    for o in ('m_64','o'):
      for ix in range(4):
        for lf in range(3):
          for vv in (0,1): J.append((ctor(k,o,ix,lf,vv),(k,o,ix,lf,vv)))
  ev(J,out='hp/ib5',top=8); s=open(S+'/hp/ib5.cpp').read(); show(s,w=180); raw(s,n=0,m=12)
