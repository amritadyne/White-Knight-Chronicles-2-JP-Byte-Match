import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v523 import *
for zz in 'HGKE':
  B=comp(SY3,base('d','a',zz),HK); i=[j for j,l in enumerate(B) if l.startswith('lwz r') and l.endswith(',112(r1)')][0]; k=[j for j,l in enumerate(B) if l.startswith('vmaddfp')][0]
  print(zz,'|'.join(B[i+4:i+14]),'###','|'.join(B[k-16:k+14]))
import bat; B=bat.target('01023548'); i=[j for j,l in enumerate(B) if l.startswith('lwz r') and l.endswith(',112(r1)')][0]; k=[j for j,l in enumerate(B) if l.startswith('vmaddfp')][0]
print('T','|'.join(B[i+5:i+15]),'###','|'.join(B[k-16:k+14]))
