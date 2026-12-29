exec(open('/tmp/claude-0/xt21.py').read().split("a='if (!stub")[0])
a='if (!stub_000fb998(s, &r, 0, 0)) { er(s, 4302); fn_000c09dc(s, s->h4, s->k, 0, 0, 5); return 0; } p->h6 = 8; return 0; }'
assert a in s
f='er(s, 4302); fn_000c09dc(s, s->h4, s->k, 0, 0, 5);'
L=[('ok',s.replace(a,'if (stub_000fb998(s, &r, 0, 0)) { p->h6 = 8; return 0; } '+f+' return 0; }')),('brk',s.replace(a,'if (stub_000fb998(s, &r, 0, 0)) p->h6 = 8; else { '+f+' } return 0; }')),('brk2',s.replace(a,'if (!stub_000fb998(s, &r, 0, 0)) { '+f+' } else p->h6 = 8; return 0; }')),('brk3',s.replace(a,'if (stub_000fb998(s, &r, 0, 0)) { p->h6 = 8; } else { '+f+' } break; }'))]
import itertools
T=s; best(L)
# case3/case6 forms as well
b3='if (!stub_000fbc24(s, &r)) {'; i=s.find(b3); print(i)
if i>=0:
    e=s.index('} p->h6 = 6; return 0; }',i); fb=s[i+len(b3):e]
    best([('c3',s[:i]+'if (stub_000fbc24(s, &r)) { p->h6 = 6; return 0; }'+fb+'}'+s[e+len('} p->h6 = 6; return 0; }'):]),('c3e',s[:i]+'if (stub_000fbc24(s, &r)) p->h6 = 6; else {'+fb.replace('return 0;','')+'} return 0; }'+s[e+len('} p->h6 = 6; return 0; }'):])])
open('build/heron/uk/00118cc4.cpp','w').write(s)
