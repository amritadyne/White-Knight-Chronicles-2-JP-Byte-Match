from g3 import *
b=b.replace('#define XS_FILLG 1','#define XS_FILLG 1\n#define XS_TDW 1')
if __name__=='__main__':
  if 0: ev([(ap(b,W[k],X[x]),k+x) for k in ('0','s3','s7') for x in ('0','z1','z4','v1')],out='gm4')
  for k in('0','z1'): O=O_(ap(b,X[k])); print(' | '.join(O[46:75]))
  print(' | '.join(T_()[46:75]))
  show(ap(b,X['z1']),w=150)
