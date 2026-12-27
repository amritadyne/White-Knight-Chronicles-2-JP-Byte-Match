import os,sys,bat; from concurrent.futures import ProcessPoolExecutor; S=os.environ['S']; os.environ.setdefault('FL','-O3 -fno-strict-aliasing -fno-exceptions')
def g(a):
    try: return bat.score(a,[open(S+'/keep/hj_%s.cpp'%a).read()],w=1)[0][0],a
    except Exception as e: return 998,a
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: r=sorted(p.map(g,open(S+'/a3').read().split()))
    open(S+'/score.txt','w').write('\n'.join('%s %d'%(a,x) for x,a in r)); print(' '.join('%s:%d'%(a,x) for x,a in r if x<=20))
