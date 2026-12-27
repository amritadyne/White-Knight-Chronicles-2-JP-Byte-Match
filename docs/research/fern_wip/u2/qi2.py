exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b0bc8c.cpp').read(); b='q->a = a; q->d = d; q->c = c; q->b = b;'; print(s.count(b)); V=[]
for p in itertools.permutations(('q->a = a;','q->b = b;','q->c = c;','q->d = d;')):
  z=s.replace(b,' '.join(p)); V+=[z]
  V.append(z.replace('p->m_12.p(a, b, c, d);','Vt* v = &p->m_12; v->p(a, b, c, d);'))
  V.append(z.replace('E8* q = (E8*)fn_00b2e4dc(n * 8, 16);','void* m = (void*)fn_00b2e4dc(n * 8, 16); E8* q = (E8*)m;'))
  V.append(z.replace('E8* q = (E8*)fn_00b2e4dc(n * 8, 16);','E8* q = (E8*)fn_00b2e4dc(n * 8, 16); E8* o = m_8;').replace('fn_00bc8580(q, m_8','fn_00bc8580(q, o'))
go('00b0bc8c',V,'u2_00b0bc8c.cpp')
