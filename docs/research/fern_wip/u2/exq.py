import sys,os,re; PR9=sys.argv[1:]
from rdmp import rdump; from tdmp import dump; S=os.environ['S']
s=open(PR9[0]).read()
if len(PR9)>2: s=eval(PR9[2])(s)
rdump(s,PR9[1]); t=open(S+'/dmp/'+PR9[1]+'/a.cpp.00.expand').read()
print([m.start() for m in re.finditer('x',t)][:0])
for m in re.finditer(r'compare:CC \(reg((?:/\w)*):SI (\d+)[^\n]*\n? *\(reg((?:/\w)*):SI (\d+)[^\n]*',t): 
    print(m[2],m[4], ' <- ', *[re.sub(r'\s+',' ',x)[:90] for r in (m[2],m[4]) for x in re.findall(r'\(set \(reg[^ ]* %s\b[^\n]*\n[^\n]*'%r,t)[:2]])
