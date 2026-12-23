exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re,itertools
s=rd(0x47d2ac); T={'0':s}
i=s.index('struct Sub {'); j=s.index('\n',i)
k0=s.index('r->a',s.index('return 1',s.index('fn_0047d2ac('))-400 if 0 else s.index('__builtin_sqrtf')); k1=s.index('return 1;',k0)
for bits in itertools.product((0,1),repeat=4):
  for ef in ('char* e; int f;','Any e; int f;','char* e; Any f;'):
    for od in ('abcd','cdab','acbd','badc'):
      F=dict(a='s',b='t',c='x',d='y')
      dl=' '.join(('Any ' if b else ('char* ' if n in 'ab' else 'int '))+n+';' for n,b in zip('abcd',bits))
      st=' '.join(f"r->{n}{('.s' if n in 'ab' else '.i') if bits['abcd'.index(n)] else ''} = {F[n]};" for n in od)
      st+=' r->e%s = z; r->f%s = v; r->g = w; r->h = f0; r->i = f1; '%('.s' if 'Any e' in ef else '','.i' if 'Any f' in ef else '')
      T[f'{bits}{ef}{od}']=s[:i]+'struct Sub { '+dl+' int u[2]; '+ef+' u16 g; float h, i; int z_; };'+s[j:k0]+st+s[k1:]
fam.sv(0x47d2ac,T,4)
