exec(open(__import__('os').environ['S']+'/u2/rg4.py').read().split("for p in iter")[0].replace("/keep/qz_00b2e754.cpp","/rg_base.cpp"))
for p in itertools.permutations('wvt'):
  for k in range(4):
    q=[L[c] for c in p]; q.insert(k,'o->a = b->m_40;')
    for st in ('o->b = w; o->d = v; o->c = v; o->e = t; b->m_52 = 1;','b->m_52 = 1; o->b = w; o->d = v; o->c = v; o->e = t;'):
      V.append(s.replace(a,' '.join(q)+' '+st).replace('\nextern Gm','\nGm'))
g3('00b2e754',V[:48])
