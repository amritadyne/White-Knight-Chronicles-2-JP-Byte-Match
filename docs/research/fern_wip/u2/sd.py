import sys,os,bat; S=os.environ['S']
for a in sys.argv[2:]:
    for l in open(S+'/best.txt'):
        x=l.split()
        if x[0]==a and len(x)>2: b=x
    p=[d+b[2] for d in(S+'/keep/',S+'/best/',S+'/') if os.path.exists(d+b[2])][0]
    s=open(p).read(); r,D=bat.score(a,[s],n=1,fl=b[3:]); print('##',a,r[0]); print(s[-int(sys.argv[1]):]); bat.show(a,D[0],700)
