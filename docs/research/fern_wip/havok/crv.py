"""crv.py ADDR FILE REGEX: every way to name the four permutes and two masks of a cross product, applied to the method body matched by REGEX (group 1 = body)."""
from hv1 import *; import itertools
def forms(a='a.q',b='b.q',pa='pa_()',pb='pb_()',out='q = %s;'):
  T={'A1':'vec_perm(%s, %s, PA)'%(a,a),'B1':'vec_perm(%s, %s, PB)'%(b,b),'A2':'vec_perm(%s, %s, PB)'%(a,a),'B2':'vec_perm(%s, %s, PA)'%(b,b)}
  F=[]
  for mk in ('','ab','ba'):
    M={'':'','ab':'const B4 A = %s; const B4 B = %s; '%(pa,pb),'ba':'const B4 B = %s; const B4 A = %s; '%(pb,pa)}[mk]
    ea,eb=('A','B') if mk else (pa,pb)
    for r in range(5):
      for sub in itertools.permutations(T,r):
        for x in (0,1):
          t=M+''.join('const V4 %s = %s; '%(n,T[n]) for n in sub)
          g=lambda n:n if n in sub else T[n]
          m='vec_madd(%s, %s, ZERO())'%(g('A1'),g('B1'))
          if x: t+='const V4 X = %s; '%m; m='X'
          t+=out%('vec_nmsub(%s, %s, %s)'%(g('A2'),g('B2'),m))
          F.append((t.replace('PA',ea).replace('PB',eb),(mk,sub,x)))
  return F
if __name__=='__main__':
  a,f,rx=sys.argv[1:4]; s=open(f).read(); init(a,s); m=re.search(rx,s); J=[(s,'0')]+[(s[:m.start(1)]+t+s[m.end(1):],n) for t,n in forms()]
  print(len(J)); ev(J,out='hp/crv_%s'%a,top=5); raw(open(S+'/hp/crv_%s.cpp'%a).read(),n=0,m=20)
