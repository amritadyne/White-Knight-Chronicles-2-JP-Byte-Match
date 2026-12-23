exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x479514); i=s.index('Rec* r = M->rec;'); j=s.index('It* p = M->rec->list;'); 
T={}
U_='union Any { int i; float f; u32 u; void* v; };\n'
s=s.replace('struct It {',U_+'struct It {',1) if 'union Any' not in s else s
i=s.index('Rec* r = M->rec;'); j=s.index('It* p = M->rec->list;')
for n_ in ('int n','Any n'):
 for l in ('It* list','Any list'):
  z=s.replace('struct Rec { char p[8]; int n; It* list;',f'struct Rec {{ char p[8]; {n_}; {l};'); assert 'char p[8]; '+n_ in z, s[:600]
  i=z.index('Rec* r = M->rec;'); j=z.index('It* p = M->rec->list;')
  N='n.i' if 'Any' in n_ else 'n'; LL='list.v' if 'Any' in l else 'list'; LS='(It*)' if LL=='list' else ''
  for k,b in dict(a=f'M->rec->{N} = n; u32 m = n; u32 s = n * 16; if (s) {{ M->rec->{LL} = {LS}fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->{LL}, 0, s); }} else {{ M->rec->{LL} = 0; return 1; }} ',b=f'Rec* r = M->rec; r->{N} = n; u32 m = n; u32 s = n * 16; if (s) {{ r->{LL} = {LS}fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->{LL}, 0, s); }} else {{ M->rec->{LL} = 0; return 1; }} ',c=f'M->rec->{N} = n; u32 m = n; u32 s = n * 16; if (!s) {{ M->rec->{LL} = 0; return 1; }} M->rec->{LL} = {LS}fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->{LL}, 0, s); ').items():
    T[k+n_+l]=z[:i]+b+z[j:].replace('M->rec->list','(It*)M->rec->'+LL)
fam.sv(0x479514,T,4)
