import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/00681ebc.cpp').read(); i=s.index('void* w = m->k404;')+18; H=s[:i]; print(ns(s))
c1='const char** e = fn_00033138(s->k36->k4016, id, 1); if (e) {'
E=c1+' fn_005eb8b8(s->k36, sx(e)); fn_00bc7eb0(m, w, sx(e), fn_00048e64(m, 126, 100)); }'
F=c1+' fn_005eb8b8(s->k36, sx(e)); fn_00bc7eb0(m, w, sx(e), 126); }'
A='fn_0004eb20(m, w, fn_00048e64(m, 126, 100), 0)'; B='fn_0004eb20(m, w, 126, 0)'
hd={'sw':f'int a = 0, b; switch (s->g()) {{ case 0: b = {B}; break; default: a = {A}; b = {B}; }}',
'sw1':f'int a = 0, b; switch (s->g()) {{ case 0: b = {B}; break; case 1: a = {A}; b = {B}; }}',
'sw2':f'int a = 0; switch (s->g()) {{ case 1: a = {A}; }} int b = {B};',
'sw3':f'int a, b; switch (s->g()) {{ case 0: a = 0; b = {B}; break; default: a = {A}; b = {B}; }}',
'i':f'int g = s->g(); int a = 0; if (g) a = {A}; int b = {B};','i2':f'int g = s->g(); int a = 0; if (g == 1) a = {A}; int b = {B};','i3':f'bool g = s->g(); int a = 0; if (g) a = {A}; int b = {B};','i4':f'int a = 0; if (s->g()) a = {A}; int b = {B};','i5':f'int a = s->g(); if (a) a = {A}; int b = {B};','i6':f'int a = s->g() && {A}; int b = {B};','i7':f'int a = s->g() ? {A} : 0; int b = {B};','i8':f'bool a = s->g() && {A}; int b = {B};',
'i9':f'int a = s->g(); if (a) {{ int x = {A}; int b = {B}; if (x) {{ {E} return 0; }} if (!b) return 0; }} else if (!{B}) return 0; {F} return 0; }}',
'j1':f'int a = s->g(), b; if (!a) b = {B}; else {{ a = {A}; b = {B}; }}'}
T=[f'if (a) {{ {E} }} else if (b) {{ {F} }} return 0; }}',f'if (!a) {{ if (b) {{ {F} }} }} else {{ {E} }} return 0; }}',f'if (a) {{ {E} return 0; }} if (b) {{ {F} }} return 0; }}']
R=[]
for g in ('int g() const { return b31; }','bool g() const { return b31; }','u8 g() const { return b31; }','u32 g() const { return b31; }'):
  for k,h in hd.items():
    for t in (range(3) if k!='i9' else (0,)):
      x=H.replace('int g() const { return b31; }',g)+' '+h+(T[t] if k!='i9' else '')+'\n'; R.append((ns(x),g[:5],k,t,x))
R.sort(key=lambda r:r[0]); print([r[:4] for r in R[:12]]); open('build/heron/uk/00681ebc.cpp','w').write(R[0][-1])
