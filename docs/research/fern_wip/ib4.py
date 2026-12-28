from ib1 import *
b=rp(('m_32.q = mul_(vec_sub(a.b.q, a.a.q), g_h);','{ Ar<FV>& w = m_64; } m_32.q = mul_(vec_sub(a.b.q, a.a.q), g_h);'))(t2)
i=b.index('void cv('); j=b.index('\nCx::Cx('); C=b[i:j]
C2='''void cv(const float* p, int st, int n) { m_76 = n; cvs(p, st, n, m_64); }
  static void cvs(const float* p, int st, int n, Ar<FV>& o) { const int pn = (n + 3) & ~3; o.ss(pn / 4); const float* v = p; int i = 0; for (; i < n; i++) { float* q = (float*)&o[i / 4] + (i & 3); }  } };'''
def lpf(o,ix):
  if ix==0: g=lambda f,k:'%s[i / 4].%s[i & 3] = '%(o,f)
  if ix==1: g=lambda f,k:'(&%s[i / 4].%s[0])[i %% 4] = '%(o,f)
  if ix==2: g=lambda f,k:'(&%s[i / 4].x[%d])[i %% 4] = '%(o,k*4)
  if ix==3: g=lambda f,k:'(&%s[i / 4].x[i %% 4])[%d] = '%(o,k*4)
  if ix==4: g=lambda f,k:'%s[i / 4].%s[i %% 4] = '%(o,f)
  if ix==5: g=lambda f,k:'%s[i / 4].x[i %% 4 + %d] = '%(o,k*4)
  if ix==6: g=lambda f,k:'%s[i >> 2].%s[i & 3] = '%(o,f)
  return ' '.join(g(f,k)+'v[%d];'%k for k,f in enumerate('xyz'))
def mk(ix,o,lf):
  body='const int pn = (n + 3) & ~3; %s.ss(pn / 4); const float* v = p; int i; for (i = 0; i < n; i++) { %s v = (const float*)((const char*)v + st); }\n '%(o,lpf(o,ix))
  l={0:'v = (const float*)((const char*)v - st); for (; i < pn; i++) { %s } ',1:'const float* const l = (const float*)((const char*)v - st); for (; i < pn; i++) { %s } ',2:'if (n > 0) v = (const float*)((const char*)p + st * (n - 1)); for (; i < pn; i++) { %s } '}[lf]%lpf(o,ix)
  if lf==1: a,bb=l.split('for (',1); l=a+'for ('+bb.replace('v[','l[')
  if o=='m_64': return 'void cv(const float* p, int st, int n) { m_76 = n; '+body+l+'} };'
  return 'void cv(const float* p, int st, int n) { m_76 = n; cvs(p, st, n, m_64); } static void cvs(const float* p, int st, int n, Ar<FV>& o) { '+body+l+'} };'
if __name__=='__main__':
  init('00d8ff90',b); J=[]
  for ix in range(7):
    for o in ('m_64','o'):
      for lf in range(3): J.append((b.replace(C,mk(ix,o,lf)),(ix,o,lf)))
  ev(J,out='hp/ib4',top=8); s=open(S+'/hp/ib4.cpp').read(); show(s,w=180)
