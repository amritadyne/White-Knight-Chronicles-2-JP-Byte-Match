"dst.py ADDR FILE SYM FLAGS: like dual.py with stack offsets and registers hidden"
import sys,re,difflib; import bat; from dual_c import comp
a,f,s=sys.argv[1:4]; T=bat.target(a); O=comp(s,open(f).read(),sys.argv[4:])
def nz(L): return [re.sub(r'\br(?!1\b)\d+','R',re.sub(r'-?\d+\(r1\)','S(r1)',re.sub(r'(addi r\d+,r1,)\d+',r'\1S',x.split('>')[0]))) for x in L]
t,o=nz(T),nz(O)
for g in difflib.SequenceMatcher(None,t,o,False).get_opcodes():
  if g[0]!='equal': print(g[1],g[3],'-',' | '.join(T[g[1]:g[2]]),'\n      +',' | '.join(O[g[3]:g[4]]))
