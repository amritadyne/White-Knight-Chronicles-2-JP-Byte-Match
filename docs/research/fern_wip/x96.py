from alt2 import R
import re,os
S=os.environ['S']
t=open(S+'/keep/hj_00df6f54.cpp').read()
o=re.search(r'const float a = I.m\[0\].*?(?=if \(lo)',t).group(0)
D=['const float a = I.m[0]; const float d = I.m[10]; const float b = I.m[5]; ','const float d = I.m[10]; const float b = I.m[5]; const float a = I.m[0]; ','const float a = I.m[0], b = I.m[5], d = I.m[10]; ','const float& a = I.m[0]; const float& b = I.m[5]; const float& d = I.m[10]; ','const float d = I.m[10]; const float a = I.m[0]; const float b = I.m[5]; ']
E=['const float hi = mx(a, mx(b, d)); const float lo = mn(a, mn(b, d)); ','const float lo = mn(a, mn(b, d)); const float hi = mx(a, mx(b, d)); ','const float hi = mx(a, mx(d, b)); const float lo = mn(a, mn(d, b)); ','const float hi = mx(mx(b, d), a); const float lo = mn(mn(b, d), a); ']
X=[d+e for d in D for e in E]
Y=[e.replace('(a,','(I.m[0],').replace('b','I.m[5]').replace(' d)',' I.m[10])').replace('(d,','(I.m[10],') for e in E]
F1='return (float)__fsel(a - b, a, b);'; F2='return (float)__fsel(a - b, b, a);'
R('00df6f54',[(o,X+Y),(F1,['return (float)__fsel(b - a, b, a);']),(F2,['return (float)__fsel(b - a, a, b);'])],show=300)
