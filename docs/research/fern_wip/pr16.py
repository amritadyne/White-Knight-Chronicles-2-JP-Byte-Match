exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools
hd=rd(0x49e83c); hd=hd[:hd.index('extern "C" {\nint fn_0049e83c')] if 'static inline int make' not in hd else hd[:hd.index('static inline int make')]
if 'extern M_* M;' not in hd: hd+='extern M_* M;\n'
T={}
decl={'b':'B_** b;','nb':'int* nb;','mem':'A_** mem;','na':'int* na;','cur':'int* cur;'}
bd='int x = fn_00041b4c(a); int y = fn_00041b4c(a + 1); A_* m = (A_*)fn_00031c3c(fn_0037a39c(h, 0), (x * 12 + y * 8) & ~3, 16, 0); if (!m) return 0; %s return 1;'
st={'s':'*b = (B_*)(m + x); *nb = y; *na = x; *cur = 0; *mem = m;','t':'*mem = m; *b = (B_*)(m + x); *na = x; *nb = y; *cur = 0;','u':'*mem = m; *na = x; *b = (B_*)(m + x); *nb = y; *cur = 0;','v':'*mem = m; *b = (B_*)(m + x); *nb = y; *na = x; *cur = 0;'}
ini=lambda p,o:' '.join([f'h = M->{p}.heap;']+[f'{k} = &M->{p}.{k};' for k in o])
P=list(itertools.permutations(decl))
def go_(sts,pairs):
    T={}
    for sk in sts:
        for d,o in pairs:
            for z in (0,1):
                T[sk+'|'+' '.join(d)+'|'+' '.join(o)+str(z)]=hd+'extern "C" {\nint fn_0049e83c(Value* a) {\nM->z = 0; void* h; '+' '.join(decl[k] for k in d)+' if (M->k) { '+ini('p2_',o)+' } else { '+ini('p1_',o)+' } if (!h) return 0; '+(bd%st[sk] if z==0 else (bd%st[sk]).replace('int x','Value* c = a; int x').replace('(a)','(c++)').replace('(a + 1)','(c)'))+'\n}\n}\n'
    return fam.sv(0x49e83c,T,3)
go_('v',[(d,o) for d in P[:1]+[('b','nb','mem','na','cur'),('cur','b','nb','mem','na')] for o in P])
