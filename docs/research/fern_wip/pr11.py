exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re,itertools
s=rd(0x4a21d0); decl='struct Rec { Any a, b, c, d; Any e;'
assert decl in s
T={'0':s}
for bits in itertools.product((0,1),repeat=5):
  for od in ('beafcd','abcdef','abfcde'):
    i=s.rfind('r->b.i = y;') if False else min(s.rfind(x) for x in ('r->b.i = y;','r->a.i = x;')); j=s.find('return 1;',i)
    val=dict(a='x',b='y',c='w',d='v',e='u',f='z')
    st=' '.join(f"r->{q}{'.i' if q!='f' and bits['abcde'.index(q)] else ''} = {val[q]};" for q in od)
    T[f'{bits}{od}']=(s[:i]+st+' '+s[j:]).replace(decl,'struct Rec { '+' '.join(f"{'Any' if b else 'int'} {n};" for n,b in zip('abcde',bits)))
fam.sv(0x4a21d0,T,2)
