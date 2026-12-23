# ua.py RES APPLIES OUT: diffs where the original sets r3-r10 just once more than ours
import re,sys
ap=set(open(sys.argv[2]).read().split()); r=[]
for l in open(sys.argv[1]):
    p=l.split(None,3)
    if len(p)<4 or p[1]=='0' or p[0] not in ap: continue
    L=[re.match(r'\s*(mr|clrldi|addi|lwz|li|extsw) (r[3-9]|r10),',x.partition('|')[0]) for x in p[3].split(' ; ')]
    R_=[re.match(r'\s*(mr|clrldi|addi|lwz|li|extsw) (r[3-9]|r10),',x.partition('|')[2]) for x in p[3].split(' ; ')]
    if sum(map(bool,L))>sum(map(bool,R_)): r.append(p[0])
print(len(r)); open(sys.argv[3],'w').write('\n'.join(r)+'\n')
