exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x479514); T={'0':s}
i=s.index('M->rec->n = n;'); j=s.index('It* p = '); 
for un in (0,1):
  for k,b in dict(a='M->rec->n = n; u32 m = n; u32 s = n * 16; if (s) { M->rec->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->list, 0, s); } else { M->rec->list = 0; return 1; } ',b='Rec* r = M->rec; r->n = n; u32 m = n; u32 s = n * 16; if (s) { r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->list, 0, s); } else { M->rec->list = 0; return 1; } ',c='M->rec->n = n; u32 m = n; u32 s = n * 16; if (!s) { M->rec->list = 0; return 1; } M->rec->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->list, 0, s); ').items():
    z=s[:i]+b+s[j:]
    if un: z=z.replace(' Rec* rec;',' union { Rec* rec; u32 ru; };')
    T[k+str(un)]=z
    T[k+str(un)+'x']=z.replace('Rec* rec;','volatile_ rec;') if 0 else z.replace('int n; It* list;','union { int n; void* np; }; It* list;')
fam.sv(0x479514,T,4)
