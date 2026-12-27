from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00d92a68.cpp').read()
pp=re.search(r'static inline void pp\(const hkVc& v, hkVc& o\) \{ (.*?) \} static inline float mr',s).group(1); print(pp)
hd='int m = 0; int o1 = 1; int o2 = 2; float a0 = ab(v(0)); float a1 = ab(v(1)); float a2 = ab(v(2)); '
X=[]
for h in (hd,'int m = 0; int o1 = 1; int o2 = 2; const float* p = &v(0); float a0 = ab(p[0]); float a1 = ab(p[1]); float a2 = ab(p[2]); ','int m = 0; int o1 = 1; int o2 = 2; const float* p = (const float*)&v; float a0 = ab(p[0]); float a1 = ab(p[1]); float a2 = ab(p[2]); ','int m = 0; int o1 = 1; int o2 = 2; float a2 = ab(v(2)); float a1 = ab(v(1)); float a0 = ab(v(0)); ','int m = 0; int o1 = 1; int o2 = 2; float a1 = ab(v(1)); float a0 = ab(v(0)); float a2 = ab(v(2)); '):
  for t in ('if (a1 < a0) { o1 = 0; m = 1; a0 = a1; } if (a2 < a0) { o2 = m; m = 2; } ','if (a1 < a0) { m = 1; o1 = 0; a0 = a1; } if (a2 < a0) { o2 = m; } ','if (a0 > a1) { o1 = 0; m = 1; a0 = a1; } if (a0 > a2) { o2 = m; m = 2; } '):
    for z in ('{ const V4 z = {0,0,0,0}; o.q = z; } ','o.ze(); '):
      for e in ('o(o1) = v(o2); o(o2) = -v(o1);','const float x = v(o2); const float y = v(o1); o(o1) = x; o(o2) = -y;'):
        for r in (0,1):
          b=h+t+z+e
          if r: b=b.replace('v(','p[').replace('p[0)','p[0]').replace('p[1)','p[1]').replace('p[2)','p[2]').replace('p[o1)','p[o1]').replace('p[o2)','p[o2]') if 'const float* p' in h else b+' '
          if r and '&p[' in b: continue
          X.append(b)
X=list(dict.fromkeys(X)); print(len(X))
R('00d92a68',[(pp,X),('void nz()',['void ze() { const V4 z = {0,0,0,0}; q = z; } void nz()'])],show=2500)
