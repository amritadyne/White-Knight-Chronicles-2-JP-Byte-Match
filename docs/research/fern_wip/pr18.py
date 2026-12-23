exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools,re
s=rd(0x479514); a='u32 m = n; if (!(n * 16)) { M->rec->list = 0; return 1; } u32 s = n * 16; r->list = (It*)fn_00031c3c(h, s, 16, 0); fn_00bc2f30(M->rec->list, 0, s);'
assert a in s
T={}
al='r->list = (It*)fn_00031c3c(h, S, 16, 0); fn_00bc2f30(M->rec->list, 0, S);'
for ty in ('u32','int','u64','long','unsigned long long','s64'):
  T['A'+ty]=s.replace(a,f'u32 m = n; {ty} s = n * 16; if (!s) {{ M->rec->list = 0; return 1; }} '+al.replace('S','s'))
  T['B'+ty]=s.replace(a,f'u32 m = n; {ty} s = m * 16; if (!s) {{ M->rec->list = 0; return 1; }} '+al.replace('S','s'))
  T['C'+ty]=s.replace(a,f'u32 m = n; {ty} s = n * 16; if (!s) {{ It* z = 0; M->rec->list = z; return 1; }} '+al.replace('S','s'))
  T['D'+ty]=s.replace(a,f'u32 m = n; {ty} s = n * 16; if (s) {{ '+al.replace('S','s')+' goto go; } M->rec->list = 0; return 1; go: ')
for c in ('(n << 4) == 0','n * 16 <= 0','(u32)(n * 16) < 1','n * 16 == 0u','!(n * sizeof(It))','(int)(n * sizeof(It)) == 0','(n & 0xfffffff) == 0','m * sizeof(It) == 0'):
  for S_ in ('n * sizeof(It)','m * sizeof(It)','n * 16'):
    T[c+S_]=s.replace(a,f'u32 m = n; if ({c}) {{ M->rec->list = 0; return 1; }} '+al.replace('S',S_))
fam.sv(0x479514,T,4)
