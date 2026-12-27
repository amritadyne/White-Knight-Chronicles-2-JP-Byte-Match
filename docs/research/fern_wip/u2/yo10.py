from alt import *
import itertools,bat
s=open(S+'/keep/hz_00b02e4c.cpp').read(); a='q->d = k.d; q->b = k.b; q->a = k.a; q->c = k.c; q->z = 0; q->op = 2;'; assert a in s
s0=re.sub(r'static inline void put.*\n','',s); mm='Cm* m = t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + 16;'
ST='q->d = %s; q->b = %s; q->a = %s; q->c = %s;'
V=[];N=[]
def add(n,z): N.append(n); V.append(z)
for zp in ('Z M','MZ'):
  tail='q->z = 0; q->op = 2; '+mm if zp=='Z M' else 'Cm* m = t->m_0; q->z = 0; q->op = 2; m->m_24 = 0; m->m_12 = m->m_20 + 16;'
  base=s0.replace(a+' '+mm,'@@')
  assert '@@' in base
  add('sra'+zp,base.replace('@@','Pk j = k; '+ST%('j.d','j.b','j.a','j.c')+tail))
  for perm in itertools.permutations('cdab'):
    sg=', '.join(('u16 ' if o in 'cd' else 'u32 ')+o for o in perm); ar=', '.join('k.'+o for o in perm)
    add('inl'+''.join(perm)+zp,base.replace('\nvoid f(','\nstatic inline void put(volatile Sq* q, %s) { %s }\nvoid f('%(sg,ST%tuple('dbac'))).replace('@@','put(q, %s); '%ar+tail))
  add('byval'+zp,base.replace('\nvoid f(','\nstatic inline void put(volatile Sq* q, Pk j) { %s }\nvoid f('%(ST%('j.d','j.b','j.a','j.c'))).replace('@@','put(q, k); '+tail))
  add('ref'+zp,base.replace('\nvoid f(','\nstatic inline void put(volatile Sq* q, const Pk& j) { %s }\nvoid f('%(ST%('j.d','j.b','j.a','j.c'))).replace('@@','put(q, k); '+tail))
  for st in ('volatile Pq* v = (volatile Pq*)&q->c; Pq y; y.c = k.c; y.d = k.d; y.a = k.a; y.b = k.b; *(Pq*)v = y; ','Pq y = { k.c, k.d, k.a, k.b }; *(volatile Pq*)&q->c = *(volatile Pq*)&y; ','Pq y = { k.c, k.d, k.a, k.b }; *(Pq*)&q->c = y; '):
    add('agg'+zp,base.replace('\nextern "C"','\nstruct Pq { u16 c, d; u32 a, b; };\nextern "C"',1).replace('@@',st+tail))
for x,y in list(zip(N,V)):
  if x.startswith('inl') or x.startswith('sra'): add('vk'+x,y.replace('{ Pk k; fn_00b5ccb4(x, o, &k);','{ volatile Pk k; fn_00b5ccb4(x, o, (Pk*)&k);')); 
  if x=='inlcdabMZ' : add('L',y.replace('put(q, k.c, k.d, k.a, k.b);','u16 kc = *(volatile u16*)&k.c; u16 kd = *(volatile u16*)&k.d; u32 ka = *(volatile u32*)&k.a; u32 kb = *(volatile u32*)&k.b; q->d = kd; q->b = kb; q->a = ka; q->c = kc;'))
r,D=bat.score('00b02e4c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print([(x,N[y]) for x,y in o[:12]]); bat.show('00b02e4c',D[o[0][1]],800); 
if o[0][0]<14: open(S+('/keep/hz_00b02e4c.cpp' if o[0][0] else '/gm/u2_00b02e4c.cpp'),'w').write(V[o[0][1]])
