import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n516 import *; from dual_c import comp
for lp in 'abdm':
 for e in 'bdefk':
  B=comp(SY3,mk3(lp,e,'6','0','w'),HK); i=[j for j,l in enumerate(B) if l.startswith('lwz r') and ',112(r1)' in l][0]
  print(lp,e,len(B),'|'.join(B[i+1:i+20]))
