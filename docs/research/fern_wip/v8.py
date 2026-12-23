import v7,itertools; from v7 import *
o={k:v for k,v in F['00b15308']}; F.clear()
for n in ('bw','cw'):
  b=o[n]; i=b.index('case 6: case 7'); j=b.index('case 16:'); k=b.index('case 14:'); l=b.index('default:')
  P={'b':b[i:j],'f':b[j:k],'i':b[k:l]}; e=b.index('} }',l); P['d']=b[l:e]
  for p in itertools.permutations('bfid'):
    A_('00b15308',n+''.join(p),b[:i]+' '.join(P[x] for x in p)+b[e:])
if __name__=='__main__': main()
