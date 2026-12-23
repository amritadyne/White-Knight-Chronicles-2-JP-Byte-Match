exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools
s=rd(0x47c1e8).replace('struct Rec { Any a; int b, c;','struct Rec { char* a; int b; Any c;'); T={'0':s}
import re
i=s.find('Rec* r = '); j=s.find('return 1;',i)
for p in itertools.permutations(('r->c.i = z;','r->a = s;','r->b = y;')):
    for k in ('M->k = 0; Rec* r = &M->recs[M->cur];','Rec* r = &M->recs[M->cur]; M->k = 0;','Rec* l = M->recs; int c = M->cur; M->k = 0; Rec* r = &l[c];'):
        T[k[:12]+' '.join(p)]=s[:i].replace('M->k = 0; ','')+k+' fn_00bc2f30(r, 0, sizeof(Rec)); '+' '.join(p)+' '+s[j:]
fam.sv(0x47c1e8,T,2)
