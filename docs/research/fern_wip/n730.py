import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run
t0=open(S+'/near_01031774_4.cpp').read(); sy='_Z11fn_01031774PK11Co_01031774PKtS3_S3_S3_'
i=t0.index('  Bs<E> s1, s2; u32 n2'); j=t0.index('  TAIL')
DN=['u32 n2 = l2 - f2; u32 n1 = l1 - f1;','u32 n1 = l1 - f1; u32 n2 = l2 - f2;']
AN=['int a; u32 n;','u32 n; int a;','']
CM=['n1 <= n || n2 <= n','n1 <= n || n >= n2','n >= n1 || n >= n2','n >= n1 || n2 <= n','!(n < n1 && n < n2)','!(n < n1) || !(n < n2)','n1 <= n || (m = n2, m <= n)','n1 <= n || (m = n, n2 <= m)','n1 <= n || (int)(n2 <= n) != 0','(b = n1 <= n, b) || (b = n2 <= n, b)']
UP=['f1 += n; f2 += n; n1 -= n; n2 -= n;','f1 += n; f2 += n; n2 -= n; n1 -= n;','f1 += n; n1 -= n; f2 += n; n2 -= n;','f2 += n; n2 -= n; f1 += n; n1 -= n;']
LE=['n = Tr<E>::len(f1) + 1;','n = Tr<E>::len(f1); ++n;','u32 k = Tr<E>::len(f1); n = k + 1;']
J=[]
for d,a,c,u,l,z in itertools.product(range(2),range(3),range(len(CM)),range(4),range(3),range(2)):
  L=LE[l]; A=AN[a]
  s='  Bs<E> s1, s2; '+DN[d]+'\n  if (0 < n1 && l1[-1] != 0) { s1.assign(f1, l1); f1 = s1.cstr(); }\n  if (0 < n2 && l2[-1] != 0) { s2.assign(f2, l2); f2 = s2.cstr(); }\n  '+(A if z==0 else '')+' u32 m; bool b; '+('for (; 0 < n1 && 0 < n2; ) {' if 1 else '')
  if z==1: s+=' '+A
  if a==2: s+=' int a;'; L=L.replace('n = Tr','u32 n = Tr') if l<2 else L.replace(' n = k',' u32 n = k')
  s+='\n    a = coll_01031774(f1, f2, h); if (a != 0) return a;\n    '+L+'\n    if ('+CM[c]+') return n1 < n2 ? -1 : n1 != n2;\n    '+UP[u]+' }\n'
  if a==2 and z==1: continue
  J.append((t0[:i]+s+t0[j:],'%d%d%d%d%d%d'%(d,a,c,u,l,z)))
r=run('01031774',sy,J,['-O2']); print(r[:10]); open(S+'/y_1774.cpp','w').write(J[r[0][2]][0])
