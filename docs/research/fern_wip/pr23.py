exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x48934c); T={'0':s}
T['def']=s.replace('extern Gl G;','Gl G;').replace('extern Gl G;','')
T['st']=s.replace('C* m) {','C*& m) {') 
T['int']=s.replace('extern "C" {\nstatic','extern "C" {\nstatic')
for t in ('Rec*','void*','char*','u8*'):
    T['k'+t]=re.sub(r'int stub_00487988','%s stub_00487988'%t,s).replace('return (int)1','return (int)1',1).replace('int k = ',f'{t} k = ')
    T['k'+t]=re.sub(r'(stub_00487988\(C\* m\) \{ asm\(""\); return )\(int\)1',r'\1(%s)1'%t,T['k'+t])
T['cst']=s.replace('Rec* r = &l[i];','Rec* r = &l[i]; if (!k) return 0;')
# checks as int variables
m=re.search(r'if \(!stub_00487454\(G.c\)\) return 0; Rec\* r = &l\[i\];',s)
if m:
    T['o1']=s.replace(m[0],'int o = stub_00487454(G.c); Rec* r = &l[i]; if (!o) return 0;')
    T['o2']=s.replace(m[0],'Rec* r = &l[i]; if (!stub_00487454(G.c)) return 0;')
    T['o3']=s.replace(m[0],'Rec* r = l + i; int o = stub_00487454(G.c); if (!o) return 0;')
print(bool(m),fam.sv(0x48934c,T,4))
