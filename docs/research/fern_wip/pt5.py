import pt2
from pt2 import *
c0={k:v[0] for k,v in o1.items()}; c0['L']=o1['L'][1]
R='if (o->pr > *pri) { *pri = o->pr; *cnt = 1; } else if (o->pr == *pri) ++*cnt;'
P=[]
for x in ('*tm > o->dl','g1(*tm, o->dl)','g3(*tm, o->dl)','g2(*tm, o->dl)'):
  for ty in ('bool','int','u8'):
    for u in ('unlikely(l)','l','!!unlikely(l)'):
      P+=['if (pri == 0 || cnt == 0) return false; %s l = %s; if (%s) { %s } return l;'%(ty,x,u,R),
          '%s l = false; if (pri && cnt) { l = %s; if (%s) { %s } } return l;'%(ty,x,u,R),
          '%s l = 0; if (pri && cnt) { l = %s; if (%s) { %s return true; } } return false;'%(ty,x,u,R),
          'if (pri && cnt) { %s l = %s; if (%s) { %s } return l; } return false;'%(ty,x,u,R),
          '%s l; if (pri && cnt && (l = %s, %s)) { %s return true; } return false;'%(ty,x,u,R),
          '%s l = pri && cnt && %s; if (%s) { %s return true; } return false;'%(ty,x,u,R),
          '%s l = pri && cnt && %s; if (%s) { %s } return l;'%(ty,x,u,R)]
F.clear(); add(a,[g1(dict(c0,P=p)) for p in P]); run(1500)
