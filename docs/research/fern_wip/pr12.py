exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
s=rd(0x1e4ae0)
N='(a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++))'
import re
i=s.index('float x', s.index('fn_001e4ae0(')); j=s.index('if (n > 1)',i)
T={}
for k,v in dict(a=f'float t = {N}; float x = t; float y = t; float z = t; ',b=f'float x, y, z; float t = {N}; x = t; y = t; z = t; ',c=f'float x, y, z; if (a->type == 2) z = fn_00041b94(a++); else z = (float)fn_00041b4c(a++); x = z; y = z; ',d=f'float x, y, z; if (a->type == 2) z = fn_00041b94(a++); else z = (float)fn_00041b4c(a++); y = z; x = z; ',e=f'float z = {N}; float y = z; float x = z; ',f=f'float z = {N}; float x = z; float y = z; ').items():
    T[k]=s[:i]+v+s[j:]
    T[k+'w']=re.sub(r'W_\* w = M->w; w->x = x; w->y = y; w->z = z; w->f \|=','M->w->x = x; M->w->y = y; M->w->z = z; M->w->f |=',T[k])
fam.sv(0x1e4ae0,T,3)
