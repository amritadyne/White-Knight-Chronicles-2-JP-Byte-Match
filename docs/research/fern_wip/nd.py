import bat,os,sys,difflib
S=os.environ['S']; lo,hi=int(sys.argv[1]),int(sys.argv[2])
for l in open(S+'/near.txt'):
    n,a,_=l.split()
    if lo<=int(n)<=hi:
        s=open(S+'/keep/hj_%s.cpp'%a).read(); r,D=bat.score(a,[s],w=1)
        print(a,n,' ; '.join(x for x in difflib.unified_diff(bat.target(a),D[0],n=1,lineterm='') if not x.startswith(('---','+++')))[:260])
