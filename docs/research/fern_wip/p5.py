import p1; from p1 import *
F.clear()
for pre in ('','struct'):
  X={'s':'*(char*)this = 0;','p':'p = 0;','n':'n = 0;','i':'id = -1;'}
  if pre: X['s']='st = 0;'
  for q in itertools.permutations('spni'):
    for ini in ('','p(0)','p(0), n(0)','p(0), n(0), id(-1)'):
        if any(v in ini for v in ()): continue
        r=[c for c in q if not (c=='p' and 'p(' in ini or c=='n' and 'n(' in ini or c=='i' and 'id(' in ini)]
        t=b0.replace(N0,'Nd() %s { %s a.rsv(6); }'%(': '+ini if ini else '',' '.join(X[c] for c in r)))
        if pre: t=t.replace('u8 st; u8 fl; u16 g;','union { u8 st; char s2; }; u8 fl; u16 g;')
        if t not in [x[1] for x in F.get('00b28360',[])]: F.setdefault('00b28360',[]).append((pre[:1]+ini+':'+''.join(r),t))
if __name__=='__main__': main()
