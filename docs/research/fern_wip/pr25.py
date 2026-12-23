exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x23331c); T={'0':s}
i=s.index('if (n < 3) return 1;'); b=s[i:]
T['if']=s[:i]+b.replace('if (n < 3) return 1;','if (n > 2) {').replace('return 0;','return 0; } return 1;')
T['k']=s[:i]+b.replace('if (n < 3) return 1;','if (n < 3) return 1; int m = n;').replace('n !=','m !=').replace('n - k','m - k')
T['H']=s[:i]+b.replace('if (n < 3) return 1;','if (n < 3) return 1; Obj_* H = &H_;').replace('&H_,','H,')
T['bool']=s.replace('u32 fn_000769b4(void*','u32 fn_000769b4(Obj_*') if 'struct Obj_' in s[:s.index('fn_000769b4')] else s
for w in ('u8','bool','u32'): T['t'+w]=re.sub(r'int stub_002313b0','int stub_002313b0',s).replace('u32 h = 0',f'{w} h = 0')
T['h2']=s.replace('u32 h = 0;','').replace('int k = 3;','u32 h = 0; int k = 3;')
T['h3']=s.replace('u32 h = 0;','').replace('int k = 3;','int k = 3; u32 h = 0;')
fam.sv(0x23331c,T,4)
