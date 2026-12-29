import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/004f074c.cpp').read(); k=s.index('extern "C" int fn_004f074c'); print(ns(s)); h=s[:k]
R=[]
for ref in (0,1,2):
  hh=h if ref==0 else h.replace('go(const VC&)','go(VC*)') if ref==1 else h.replace('go(const VC&)','go(const VC&) const').replace('go(const VC&) const','go(VC&)')
  g='m->go(&u);' if ref==1 else 'm->go(u);'
  for arr in range(8):
    rd=lambda v:[f'{v}[0] = fn_0003fa18(p++); {v}[1] = fn_0003fa18(p++); {v}[2] = fn_0003fa18(p++);',
      f'{{ VC& q = {v}; q[0] = fn_0003fa18(p++); q[1] = fn_0003fa18(p++); q[2] = fn_0003fa18(p++); }}',
      f'for (int i = 0; i < 3; i++) {v}[i] = fn_0003fa18(p++);',
      f'{{ float* q = (float*)&{v}; for (int i = 0; i < 3; i++) *q++ = fn_0003fa18(p++); }}',
      f'{{ float x = fn_0003fa18(p++); {v}[0] = x; x = fn_0003fa18(p++); {v}[1] = x; x = fn_0003fa18(p++); {v}[2] = x; }}',
      f'{v}[0] = fn_0003fa18(p); p++; {v}[1] = fn_0003fa18(p); p++; {v}[2] = fn_0003fa18(p); p++;',
      f'{v}[0] = fn_0003fa18(p); ++p; {v}[1] = fn_0003fa18(p); ++p; {v}[2] = fn_0003fa18(p); ++p;',
      f'((float*)(void*)&{v})[0] = fn_0003fa18(p++); ((float*)(void*)&{v})[1] = fn_0003fa18(p++); ((float*)(void*)&{v})[2] = fn_0003fa18(p++);'][arr]
    for dv in ('VC u, w;','VC u; VC w;'):
     for st,en in (('Sv* p = a + 1; int r = 0; if (n == 7) { float t = fn_0003fa18(a);','r = 1; } return r; }'),('Sv* p = a; int r; if (n != 7) r = 0; else { float t = fn_0003fa18(p++);','r = 1; } return r; }'),('Sv* p = a; if (n != 7) return 0; { float t = fn_0003fa18(p++);','return 1; } }')):
      for te in ('t / g_014a54b8->f0','T'):
        t=hh+'extern "C" int fn_004f074c(Sv* a, int n) { '+(st if te!='T' else st.replace('fn_0003fa18(','rsec('))+dv+rd('u')+rd('w')+' M* m = g_014fd470->k8; '+g+' fn_00512e68(m, w.v, '+('t' if te=='T' else te)+'); '+en+'\n'
        t=t.replace('extern "C" int fn_004f','static inline float rsec(Sv* p) { return fn_0003fa18(p) / g_014a54b8->f0; }\nextern "C" int fn_004f',1)
        R.append((ns(t),ref,arr,dv,st[:22],te,t))
R.sort(key=lambda r:r[0]); print([r[:-1] for r in R[:8]]); open('/tmp/claude-0/s/f074.cpp','w').write(R[0][-1])
