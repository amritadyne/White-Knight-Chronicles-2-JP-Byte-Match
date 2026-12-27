import sys,bat
for x in sys.argv[1:]:
    a,f=x.split('='); r,D=bat.score(a,[open(f).read()]); print(a,r); bat.show(a,D[0],1500)
