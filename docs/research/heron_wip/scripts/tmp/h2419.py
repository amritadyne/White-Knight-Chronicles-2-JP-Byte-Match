exec(open('build/heron/wt3.py').read())
import re,itertools
s=open('/tmp/claude-0/z0_00116150.cpp').read()
s=re.sub(r'Arg\(const char\* s\) \{.*?: 0; \}','Arg() {} Arg(const char* s) { @@C }',s,1)
s=re.sub(r'Arg a\((fn_005b2308\(m, \d+u\))\);.*?a\.x = g_014a54cc;',r'const char* nn = \1; Arg a; a.n = nn; a.v = 0; int t = 0; if (nn) t = fn_00bc2f00(nn); @@P',s)
s=s[s.index('#include'):]
P=[' '.join(q) for q in itertools.permutations(['a.l = t;','a.k = 0;','a.v = v;','a.x = g_014a54cc;'])]
P+=['A16 z = g_014a54cc; '+q.replace('g_014a54cc','z') for q in P]
W('00116150',s,flags='-O2',alts=[('@@C',['n = s; v = 0; l = s ? fn_00bc2f00(s) : 0;']),('@@P',P)],mx=100,show=40)
t=s.replace('@@C','n = s; v = 0; l = s ? fn_00bc2f00(s) : 0;').replace('@@P',P[0]); open('build/try/zz.cpp','w').write(t)
