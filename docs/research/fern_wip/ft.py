def feat(B):
  i=[j for j,l in enumerate(B) if l.startswith('lwz r') and l.endswith(',112(r1)')][0]
  pre=B[:i]; post=B[i:]
  k=[j for j,l in enumerate(B) if l.startswith('vmaddfp')][0]
  return ('X' if any(l.startswith('xoris') for l in post) else '-')+('C' if any(l.startswith('cmpwi cr1') for l in pre) else '-')+str(sum(l.startswith('addi') and ',r1,1' in l for l in pre))+('A' if any(l.startswith('clrlwi') and l.endswith(',1') for l in post[:10]) else '-')+('6' if any(l.startswith('addi') and l.endswith(',6') for l in B[k-18:k]) else '-')+('Z' if any(l=='vspltisw v5,0' for l in B) else '-')+' %d'%len(B)
