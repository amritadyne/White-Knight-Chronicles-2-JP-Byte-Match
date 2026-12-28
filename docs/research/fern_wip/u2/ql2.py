from qt import *; import sys
for a in sys.argv[1:]:
    c=list(itertools.product(range(len(OP)),('do','goto'),('pl','x'))); V=[]
    for x in c: p,q=build(a,*x); V.append(PRE+p+q)
    with contextlib.redirect_stdout(io.StringIO()): r,R=go(a,V,c,0)
    print(a,len(bat.target(a)),[(''.join(map(str,x)),len(R[i][1]) if not isinstance(R[i],str) else 'E',r[i]) for i,x in enumerate(c)])
