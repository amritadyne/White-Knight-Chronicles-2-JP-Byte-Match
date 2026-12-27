import bat,sys,glob,os,re
S=os.environ['S']
for a in sys.argv[1:]:
    f=glob.glob(S+'/keep/*%s.cpp'%a)
    if not f: print(a,'none'); continue
    s,D=bat.score(a,[open(f[0]).read()]); print(a,s); bat.show(a,D[0],800)
