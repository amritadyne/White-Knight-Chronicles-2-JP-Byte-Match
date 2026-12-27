import bat,os,re,difflib,sys
from concurrent.futures import ProcessPoolExecutor
S=os.environ['S']; ok={f[:8] for f in os.listdir(S+'/hkok')}; done=set(open(S+'/m_c2.txt').read().split())
A=[f[3:11] for f in os.listdir(S+'/keep') if f.endswith('.cpp') and f[3:5]=='00' and f[3:11]>='00c80000' and f[3:11] not in ok and f[3:11] not in done]
def go(a):
    try:
        s=open(S+'/keep/hj_%s.cpp'%a).read(); r,D=bat.score(a,[s],w=1); d='\n'.join(difflib.unified_diff(bat.target(a),D[0],n=0,lineterm=''))
        m=re.search(r'^-lwz r9,X\(r2\)',d,re.M) and re.search(r'^\+lwz r0,X\(r2\)',d,re.M) and re.search(r'^\+stw r0,0\(',d,re.M)
        return r[0],a,bool(m)
    except Exception as e: return 999,a,False
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p: R=sorted(p.map(go,A))
    open(S+'/near.txt','w').write('\n'.join('%d %s %s'%x for x in R))
    print(len(R)); print([x[:2] for x in R if x[2]][:60]); print([x[:2] for x in R if x[0]<=10])
