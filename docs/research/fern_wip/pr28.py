exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re
s=rd(0x497084); T={'0':s}
print(s[s.index('T_* t = fn'):][:700])
q=re.search(r'S_\* q = &t->s; q->w = w; q->z = z;',s)
if not q: s=re.sub(r't->s\.w = w; t->s\.z = z;','S_* q = &t->s; q->w = w; q->z = z;',s)
a=s.replace('S_* q = &t->s; ','').replace('t->id != id','id != t->id')
T['a']=a.replace('M->k = 1;','S_* q = &t->s; M->k = 1;')
T['b']=a.replace('M->k = 1;','M->k = 1; S_* q = &t->s;')
T['c']=a.replace('t->name[0] = 0;','t->name[0] = 0; S_* q = &t->s;')
T['d']=a.replace('if (!t) return 0;','if (!t) return 0; S_* q = &t->s;')
T['e']=T['b'].replace('S_* q = &t->s;','S_* q = (S_*)((char*)t + 128);')
for k in 'abcd':
    x=T[k]; T[k+'z']=x.replace('q->w = w; q->z = z;','q->z = z; q->w = w;')
    T[k+'n']=x.replace('if (!t) return 0;','int ret = 0; if (!t) return ret;')
fam.sv(0x497084,T,4)
