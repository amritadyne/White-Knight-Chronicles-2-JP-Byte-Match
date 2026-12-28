from ib5 import *
x=open(S+'/best/00d8ff90.cpp').read(); init('00d8ff90',x)
fn=x[x.index('static void cvs('):x.index('\nCx::Cx(')]
i=fn.index('const float* v = p;'); hd=fn[:i]
def L(sh,p): return ' '.join('o[%s].v[%d](i & 3) = %s[%d];'%(sh,k,p,k) for k in range(3))
F={}
adv='v = (const float*)((const char*)v + st);'; bk='v = (const float*)((const char*)v - st);'
A='const float* v = p; int i; for (i = 0; i < n; i++) { '+L('i / 4','v')+' '+adv+' } '
B='for (; i < pn; i++) { '+L('i >> 2','v')+' }'
F['r']=A+bk+' '+B+' r_ = v; }'
F['lp']=A+bk+' for (; i < pn; i++) { '+L('i >> 2','v')+' v = (const float*)((const char*)v + 0); } r_ = v; }'
F['ph']=A+bk+' for (; i < pn; i++) { const float* z = v; '+L('i >> 2','z')+' v = z; } }'
F['w1']='const float* v = p; int i; for (i = 0; i < pn; i++) { '+L('i / 4','v')+' if (i < n - 1) '+adv+' }  }'
F['one']='const float* v = p; int i = 0; while (i < n) { '+L('i / 4','v')+' '+adv+' i++; } '+bk+' while (i < pn) { '+L('i >> 2','v')+' i++; } }'
F['cp']=A+'const float* w; w = (const float*)((const char*)v - st); Fl4 f; f.a = w; for (; i < pn; i++) { '+L('i >> 2','f.a')+' } }'
F['cp2']=A+'Fl4 f; f.a = v; f.a = (const float*)((const char*)f.a - st); for (; i < pn; i++) { '+L('i >> 2','f.a')+' } }'
F['cp3']='Fl4 f; f.a = p; '+A.replace('const float* v = p; ','').replace(adv,'f.a = (const float*)((const char*)f.a + st);').replace('= v[','= f.a[')+'f.a = (const float*)((const char*)f.a - st); '+B.replace('= v[','= f.a[')+' }'
F['vol']=A+'const float* const* z = &v; '+bk+' '+B.replace('= v[','= (*z)[')+' }'
F['rr']=A+'const float*& q = v; q = (const float*)((const char*)q - st); '+B.replace('= v[','= q[')+' }'
hd2=hd.replace('static void cvs(','struct Fl4 { const float* a; }; static void cvs(')
J=[(x,'0')]
for k,v in F.items():
  y=x.replace(fn,hd2+v+' };'); 
  if 'r_' in v: y=y.replace('Ar<FV>& o) {','Ar<FV>& o, const float*& r_) {').replace('cvs(p, st, n, m_64)','const float* rr = 0; cvs(p, st, n, m_64, rr)')
  J.append((y,k))
ev(J,out='hp/ib10',top=8); s=open(S+'/hp/ib10.cpp').read(); show(s)
