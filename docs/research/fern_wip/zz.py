import bat,os,sys
S=os.environ['S']
for f in sys.argv[2:]:
    a=f[-12:-4]; r,D=bat.score(a,[open(f).read()],fl=['-O2']); print(a,r); bat.show(a,D[0],int(sys.argv[1]))
