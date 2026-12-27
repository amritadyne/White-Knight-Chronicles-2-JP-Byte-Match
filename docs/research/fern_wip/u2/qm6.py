exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/bs/00b6bb54.cpp').read()
ini='f12 = 0; f8 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f4 = 0; f24 = 0;'
V=[]
for t in itertools.product(('u32','char*','N*'),repeat=2):
 for g in itertools.product(('u32','char*'),repeat=4):
  d='%s f0; %s f4; %s f8; %s f12; %s f16; %s f20; %s f24, f28;'%(t[0],t[1],g[0],g[1],g[2],g[2],g[3])
  for o in (ini,'f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0;','f12 = 0; f8 = 0; f4 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f24 = 0;','f28 = 0; f24 = 0; f20 = 0; f16 = 0; f12 = 0; f8 = 0; f4 = 0; f0 = 0;'):
   z=s.replace('u8 f0; N* f4; u32 f8, f12, f16, f20, f24, f28;',d).replace(ini,o)
   z=z.replace('N* o = h->n; h->n = n; n->f4 = o;','N* o = h->n; h->n = n; n->f4 = (__typeof__(n->f4))o;'); V.append(z)
go('00b6bb54',V,'u2_00b6bb54.cpp')
