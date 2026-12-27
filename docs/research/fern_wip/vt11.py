import bat,os,re,difflib
from concurrent.futures import ProcessPoolExecutor
S=os.environ['S']; ok={f[:8] for f in os.listdir(S+'/hkok')}
A=[l.split()[1] for l in open(S+'/near.txt') if l.split()[1] not in ok and int(l.split()[0])<400]
def go(a):
    s=open(S+'/keep/hj_%s.cpp'%a).read(); r,D=bat.score(a,[s],w=1); d=list(difflib.unified_diff(bat.target(a),D[0],n=0,lineterm=''))
    def st(c): 
        L=set()
        for x in d:
            m=re.match(re.escape(c)+r'(?:lwz (r\d+),X\(r2\)|stw (r\d+),0\(r\d+\))$',x)
            if m: L.add((m[1] or m[2], 'l' if m[1] else 's'))
        return {r for r,k in L if (r,'l') in L and (r,'s') in L}
    return r[0],a,sorted(st('-')),sorted(st('+'))
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p:
        for x in sorted(p.map(go,A)):
            if x[2] and x[3] and x[2]!=x[3]: print(*x)
