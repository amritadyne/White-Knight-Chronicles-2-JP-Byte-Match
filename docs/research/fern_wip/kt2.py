import os,re;S=os.environ['S'];t=open(S+'/kt1.py').read()
a=t.index("I=[]\n"); b=t.index("sg4=[")
nx='''I=[]
Z={'c':['t.c0','t.col(1)','t.col(2)','t.c3'],'d':['t.c0','t.c1','t.c2','t.c3'],'r':['((M3&)t).a','((M3&)t).col(1)','((M3&)t).col(2)','t.c3']}
for k,q in Z.items():
  for a in ('%s.at(0) = 1.0f; %s.at(1) = 1.0f; %s.at(2) = 1.0f; ','((UF&)%s).f[0] = 1.0f; ((UF&)%s).f[1] = 1.0f; ((UF&)%s).f[2] = 1.0f; '):
    dd=a%tuple(q[:3])
    for z in (' '.join('%s.zero();'%x for x in q[:3])+' ','{ const V4 z = ZERO(); '+' '.join('%s.q = z;'%x for x in q[:3])+' } '):
      I.append(idt(z+dd+q[3]+'.zero();')); I.append(idt(z+q[3]+'.zero(); '+dd)); I.append(idt(q[3]+'.zero(); '+z+dd))
'''
t=t[:a]+nx+t[b:]
t=t.replace("XX=['((UF&)h).i[I] ^= ((const UF&)d).i[I] & 0x80000000;',","XX=[").replace(",'((UF&)h).i[I] = ((UF&)h).i[I] ^ (((const UF&)d).i[I] & 0x80000000);'","").replace('kt1','kt2')
exec(compile(t,'x','exec'))
