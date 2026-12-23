import sys,struct,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
S='/tmp/claude-0/s/551377546439/scratchpad/'
n=0;tot=0;b=0;out=[]
for l in open(S+'why5.txt'):
    if 'jump into a loop' not in l: continue
    a=int(l.split()[0],16); z=W['F'][a]; w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); tot+=1; hit=None
    for p in range(1,len(w)-1):
        if w[p]>>26!=16: continue
        x=lift._branch_t(p,w[p]); h=p+1
        if x is None or x<=h: continue
        for q in range(h,len(w)):
            if w[q]>>26==16 and lift._branch_t(q,w[q])==h and (w[q]>>16)&0x1f==(w[p]>>16)&0x1f:
                k=0
                while p-1-k>=0 and w[p-1-k]==w[q-1-k] and q-1-k>=h: k+=1
                if k: hit=(p,q,k,x-q)
    if hit: n+=1; b+=z; out.append((z,'%08x'%a,hit))
print(tot,n,b); out.sort(); print(out[:12])
