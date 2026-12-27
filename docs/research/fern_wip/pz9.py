import sys
from pw1 import *
F.clear(); a='00ac85a8'
s=open(S+'/keep/f85a8.cpp').read(); i=s.index("if (c == '\\\\' || c == '/') {"); j=s.index('nx:')
H=s[:i]; Tt=s[j:]
Ls=[]
bk=["while ((void*)--p > d && *p != '/') ;","while (d < (void*)--p && *p != '/') ;","for (;;) { p--; if ((void*)p <= d || *p == '/') break; }","do { p--; } while ((void*)p > d && *p != '/');"]
for q0 in ('if (d == (void*)p) return false;','if ((void*)p == d) return false;'):
 for bb in bk:
  for up in ('q += 2; '+q0+' '+bb,'const char* w = q + 2; '+q0+' q = w; '+bb,q0+' q += 2; '+bb):
   for l in ('','unlikely','likely'):
    for body in (
     "if (likely(!se(*q))) { if (unlikely(*q == '.')) { if (%s(se(q[1]))) { q++; goto nx; } if (q[1] == '.' && se(q[2])) { %s goto nx; } } *p++ = '/'; }",
     "if (unlikely(se(*q))) goto nx; if (unlikely(*q == '.')) { if (%s(se(q[1]))) { q += 1; goto nx; } else if (q[1] == '.' && se(q[2])) { %s goto nx; } } *p++ = '/';",
     "if (likely(!se(*q))) { if (likely(*q != '.')) *p++ = '/'; else if (%s(se(q[1]))) q++; else if (q[1] == '.' && se(q[2])) { %s } else *p++ = '/'; }",
     "if (likely(!se(*q))) { if (unlikely(*q == '.')) { if (%s(se(q[1]))) { q++; } else { if (q[1] == '.' && se(q[2])) { %s goto nx; } goto sl; } } else { sl: *p++ = '/'; } }",
     "if (likely(!se(*q))) { if (unlikely(*q == '.')) { if (!%s(se(q[1]))) { if (q[1] == '.' && se(q[2])) { %s goto nx; } } else { q++; goto nx; } } *p++ = '/'; }"):
      Ls.append(H+"if (c == '\\\\' || c == '/') { "+body%(l,up)+" } else { *p++ = c; } "+Tt.replace('(void*)p == d','d == (void*)p' if q0[4]=='d' else '(void*)p == d'))
print(len(Ls)); add(a,Ls); run(1100)
