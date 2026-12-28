# dfs.py LO HI MAXSCORE FILE: short diffs of nears
import sys,os,bat; from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; L=[l.split() for l in open(S+'/nh.txt')]; m,M=int(sys.argv[1]),int(sys.argv[2])
for a,s,f,*fl in sorted(L,key=lambda x:int(x[1])):
    if m<=int(s)<=M:
        for d in ('/keep/','/best/','/'):
            if os.path.exists(S+d+f): break
        else: print(a,'nofile'); continue
        src=open(S+d+f).read()
        try:
            r,D=bat.score(a,[src],n=1,fl=fl); print('##',a,r[0],len(src)); bat.show(a,D[0],420)
        except Exception as e: print(a,repr(e)[:80])
