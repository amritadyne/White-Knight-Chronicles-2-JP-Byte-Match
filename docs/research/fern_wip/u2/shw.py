import sys; a=sys.argv[1:]
from pos import *
F=open(S+'/dl_ffi/'+a[0]).read()
for p in map(int,a[1].split(',')):
    b=comp1((7300000+p,F+''.join('extern int d%d;'%k for k in range(p))+'\n'))[1].get('.fn_'+A); o=bat.norm(bat.parse('\n'.join(b)))
    print('==',p,bat.sc(t,o)); 
    for tag,i,e,k,l in difflib.SequenceMatcher(None,t,o,autojunk=False).get_opcodes():
        if tag!='equal': print(i,'T:',' ; '.join(t[i:e])[:260],'\n     M:',' ; '.join(o[k:l])[:260])
