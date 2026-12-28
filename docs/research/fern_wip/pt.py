import sys,bat
for a in sys.argv[1:]:
  T=bat.target(a); print('==',a,len(T)); print(' ; '.join(T))
