import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n516 import *; from dual_c import comp
for lp in 'adb':
 for zz in 'ijn':
  for ww in 'wc':
   B=comp(SY3,mk3(lp,'a','6',zz,ww),HK); i=[j for j,l in enumerate(B) if l.startswith('lwz r') and ',112(r1)' in l][0]
   j=[k for k,l in enumerate(B) if l.startswith('vmaddfp')][0]
   print(lp,zz,ww,len(B),'|'.join(B[i+2:i+20]),' ### ','|'.join(B[j-16:j+3]))
