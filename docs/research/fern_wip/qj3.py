import re
import qj2,qj1
from qj2 import *
from rj import rand
m=re.search(r'struct V \{[^\n]*?((?:u32|int|void\*) a[^\n]*?\be;)',qj1.h); print(m[0]); qj1.h=qj1.h.replace(m[1],'@{V}',1)
o1['V']=['void* a; void* b; void* c; s64 d; void* e;',m[1]]
i=qj1.h.rindex('if (unlikely(c)) {'); print(qj1.h[i:])
qj1.h=qj1.h[:i]+'@{Z}'
A='add(&t->cnt, 1); M* m = &t->m; fn_00adfe40(m); e->seq = t->seq++; e->on = true; e->tm = tb(); fn_00adfd88(m);'
Bz='e->ty->er = 0; e->cb(t, t->md, 2, e); e->cb(t, t->md, 3, e);'
Cz='e->ty->er = 0x80010708; e->cb(t, t->md, 3, e);'
U=['if (unlikely(c)) { @K if (@6->st == 11) c = false; } ','if (unlikely(c)) { if (tc(@6)) c = false; } ','if (unlikely(c) && tc(@6)) c = false; ','if (unlikely(c)) c = !tc(@6); ','if (unlikely(c)) { if (@6->st == 10) tr(@6); if (@6->st == 11) c = false; } ']
W=['if (!c && !z) { A } else if (z) { B } else { C }','if (!c && !unlikely(z)) { A } else if (unlikely(z)) { B } else { C }','if (c || unlikely(z)) { if (unlikely(z)) { B } else { C } } else { A }','if (!(c || unlikely(z))) { A } else if (!unlikely(z)) { C } else { B }','if (likely(!z) && !c) { A } else if (z) { B } else { C }','if (!c && likely(!z)) { A return; } if (!unlikely(z)) { C } else { B }','bool g = !c; if (g && !unlikely(z)) { A } else if (!unlikely(z)) { C } else { B }']
W=[w.replace('A',A).replace('B',Bz).replace('C ',Cz+' ') for w in W]
o1['Z']=[u+w+' }' for u in U for w in W]
def g(c):
    x=qj1.h.replace('@{V}',c['V']).replace('@{Z}',c['Z'])
    old=qj1.h; qj1.h=x
    try: return qj1.g(c)
    finally: qj1.h=old
if __name__=='__main__':
    import sys
    rand(a,o1,g,float(sys.argv[1]),['V','O','I','TW','Z']+[k for k in '12356789abcde'])
