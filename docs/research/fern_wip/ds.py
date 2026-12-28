"python3 ds.py ADDR FILE SYM FLAGS : shape diff"
import sys,difflib,bat; from sh import nz; from dual_c import comp
a,f,s=sys.argv[1:4]; fl=sys.argv[4:]; T=bat.target(a); O=comp(s,open(f).read(),fl); t,o=nz(T),nz(O)
for g in difflib.SequenceMatcher(None,t,o,False).get_opcodes():
  if g[0]!='equal': print(g[1],g[3],'-',' | '.join(T[g[1]:g[2]]),'\n      +',' | '.join(O[g[3]:g[4]]))
