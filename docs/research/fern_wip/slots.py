"slots.py ADDR FILE SYM FLAGS: sequence of addi rN,r1,OFF in target and ours"
import sys,re,bat; from dual_c import comp
a,f,s=sys.argv[1:4]
for L in (bat.target(a),comp(s,open(f).read(),sys.argv[4:])):
  print(' '.join('%d:%s'%(i,m.group(1)) for i,x in enumerate(L) for m in [re.match(r'addi r\d+,r1,(\d+)$',x)] if m))
