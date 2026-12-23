import sys,struct,re,collections; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
why={int(l.split()[0],16):l[9:60].strip() for l in open('/tmp/claude-0/s/551377546439/scratchpad/why5.txt')}
C=collections.Counter();n=0;b=0;Y=collections.Counter()
for a,z in W['F'].items():
    if a>=0xbd0000: continue
    w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); hit=any(x>>26==18 and x&1 and lift.branch_target(a+4*i,x)==0xbc3340 for i,x in enumerate(w))
    if hit: C[a in m]+=1; Y[('match' if a in m else why.get(a,'lifts'))]+=1; b+=z*(a not in m)
print(C,b); print(Y.most_common(12))
