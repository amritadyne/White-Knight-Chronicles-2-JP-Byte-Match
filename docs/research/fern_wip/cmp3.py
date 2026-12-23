import re,collections,sys
rd=lambda p:{int(m[1],16) for m in re.finditer(r'^([0-9a-f]{8}).*MATCH',open(p,errors='replace').read(),re.M)}
A=rd('/home/user/land/build/check_base25.log'); B=rd('/home/user/bmtree/build/check_o3.log')
C=collections.Counter()
for a in A|B: C[(a>>19, 'both' if a in A and a in B else 'O2 only' if a in A else 'O3 only')]+=1
for k in sorted({x[0] for x in C}): print(hex(k<<19),[C[(k,t)] for t in('both','O2 only','O3 only')])
open('/tmp/claude-0/s/551377546439/scratchpad/o2only.txt','w').write('\n'.join('%08x'%a for a in sorted(A-B)))
