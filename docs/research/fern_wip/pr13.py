exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools
s=rd(0x44df5c); o='r->cur = 0; r->n = 1; r->list = 0;'; assert o in s
T={}
for p in itertools.permutations(o.split('; ')):
    p=[x.rstrip(';')+';' for x in p]
    T[' '.join(p)]=s.replace(o,' '.join(p)); T['u'+' '.join(p)]=s.replace(o,' '.join(p)).replace('It* list; u16','union { It* list; int li; }; u16').replace('r->list = 0;','r->li = 0;')
    T['v'+' '.join(p)]=s.replace(o,' '.join(p)).replace('u16 n, cur','union { u16 n; s16 sn; }; union { u16 cur; s16 sc; }')
fam.sv(0x44df5c,T,2)
s=rd(0x1e4ae0)
i=s.index('float x', s.index('fn_001e4ae0(')); j=s.index('if (n > 1)',i)
N='(a->type == 2 ? fn_00041b94(a++) : (float)fn_00041b4c(a++))'
T={}
H1='static inline float num(Value*& a) { if (a->type == 2) return fn_00041b94(a++); return (float)fn_00041b4c(a++); }\n'
H2='static inline float num(Value*& a) { float f; if (a->type == 2) f = fn_00041b94(a++); else f = (float)fn_00041b4c(a++); return f; }\n'
H3='static inline float num(Value*& a) { Value* b = a++; if (b->type == 2) return fn_00041b94(b); return (float)fn_00041b4c(b); }\n'
H4='static inline float num(Value* a) { if (a->type == 2) return fn_00041b94(a); return (float)fn_00041b4c(a); }\n'
for hn,H,c in (('1',H1,'num(a)'),('2',H2,'num(a)'),('3',H3,'num(a)'),('4',H4,'num(a++)')):
  for k,v in dict(a='float x = N; float y = x; float z = x; ',b='float x, y, z; x = y = z = N; ',c='float x, y, z; z = N; x = y = z; ',d='float v = N; float x = v, y = v, z = v; ').items():
    q=s[:i]+v+s[j:]; q=q.replace(N,c).replace('= N',f'= {c}').replace('extern "C" {\nint fn_001e4ae0',H+'extern "C" {\nint fn_001e4ae0'); T[hn+k]=q
fam.sv(0x1e4ae0,T,3)
