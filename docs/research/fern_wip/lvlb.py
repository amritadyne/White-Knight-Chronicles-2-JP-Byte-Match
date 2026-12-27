# lvl.py ADDR...: insert 1-4 empty class levels above each class of the kept source (the register that
# holds a stored vtable pointer counts the dead stores before it: r0, r9, r11, r10, r8, r7, r6 ...)
import bat,os,re,sys
from concurrent.futures import ProcessPoolExecutor
S=os.environ['S']
def chain(k,b,n,st):
    r=''; prev=b
    for i in range(n):
        L='%s_L%d'%(k,i)
        c={'d':'virtual ~%s() {} '%L,'n':'','v':'virtual ~%s(); '%L}[st[0]]
        if 'a' in st:
            for m in range(0,7):
                A=['A%d'%j for j in range(m)]
                c+=('template <%s> '%', '.join('class '+x for x in A) if m else '')+'%s(%s) : %s(%s) {} '%(L,', '.join(('const %s& a%d' if 'r' in st else '%s a%d')%(x,j) for j,x in enumerate(A)),prev,', '.join('a%d'%j for j in range(m)))
        r+='struct %s : %s { %s}; '%(L,prev,c); prev=L
    return r,prev
def gen(s):
    V=[]
    for m in re.finditer(r'struct (\w+) : (?:public )?(\w+) \{',s):
        k,b=m[1],m[2]
        if k.startswith('hkRef') and b!='hkBaseObject': continue
        e=s.find('struct ',m.end()); 
        d=0;j=m.end()-1
        while True:
            if s[j]=='{': d+=1
            if s[j]=='}':
                d-=1
                if d==0: break
            j+=1
        body=s[m.end():j]
        for st in ['d','n','da','na','dar','nar','v','va']:
            for n in (1,2,3,4):
                r,p=chain(k,b,n,st)
                nb=re.sub(r'([:,] )%s\('%b,lambda q:q[1]+p+'(',body)
                t=s[:m.start()]+r+'struct %s : %s {'%(k,p)+nb+s[j:]
                t=re.sub(r'(%s::%s\([^{;]*?[:,] )%s\('%(k,k,b),lambda q:q[1]+p+'(',t)
                V.append((k,st,n,t))
    return V
def go(a):
    f=S+'/keep/hj_%s.cpp'%a; s=open(f).read(); b0=bat.score(a,[s],w=1)[0][0]; best=b0; how=[]
    for rnd in range(3):
        V=gen(s); r,D=bat.score(a,[v[3] for v in V],w=1); k=min(range(len(V)),key=lambda i:r[i])
        if r[k]>=best: break
        best=r[k]; s=V[k][3]; how.append(V[k][:3])
        if best==0: break
    return a,b0,best,how,s
if __name__=='__main__':
    import kp
    with ProcessPoolExecutor(int(os.environ.get('W','4'))) as p:
        for a,x,y,h,s in p.map(go,sys.argv[1:]):
            print(a,x,'->',y,h,flush=True)
            if y<x and not (y==0 and kp.keep(a,s)): open(S+'/keep/hj_%s.cpp'%a,'w').write(s)
