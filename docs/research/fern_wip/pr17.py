exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools,re
s=rd(0x47a474)
i=s.index('struct Sub {'); j=s.index('\n',i); k=s.rindex('*(char**)&r->a = s;'); k2=s.index('return 1;',k)
T={}
for bits in itertools.product((0,1),repeat=5):
  for od in ('abcde','cdabe','cabde','bacde','badce'):
    ty=lambda n,b:('Any' if b else 'char*' if n in 'ab' else 'int')+' '+n+';'
    v=dict(a='s',b='t',c='x',d='y',e='z')
    sd='struct Sub { '+' '.join(ty(n,b) for n,b in zip('abcd',bits))+' u8 f; int x; '+ty('e',bits[4])+' int y; };'
    st=' '.join((f'*({"char**" if n in "ab" else "int*"})&' if 0 else '')+f'r->{n}'+(('.s' if n in 'ab' else '.i') if bits['abcde'.index(n)] else '')+f' = {v[n]};' for n in od)
    T[f'{bits}{od}']=(s[:i]+sd+s[j:k]+st+' '+s[k2:])
s0=list(T.values())[0]
if 'char* s;' not in s0[:900]: T={k:re.sub(r'union Any \{[^}]*\}','union Any { int i; float f; u32 u; char* s; }',t) for k,t in T.items()}
fam.sv(0x47a474,T,3)
s=rd(0x4a1ff8); T={'0':s}
b=s[s.index('if (!stub_0049d30c(M))'):s.rindex('return 1;')]
rest=b.split('if (M->busy) return 1; ')[1]
T['n1']=s.replace(b,'int ret = 0; if (stub_0049d30c(M)) { if (M->busy) return 1; '+rest+' ret = 1; } return ret; ').replace('return ret; return 1;','return ret;')
T['n2']=s.replace(b,'if (stub_0049d30c(M)) { if (M->busy) return 1; '+rest+' return 1; } return 0; ').replace('return 0; return 1;','return 0;')
T['n3']=s.replace(b,'if (stub_0049d30c(M)) { if (!M->busy) { '+rest+' } return 1; } return 0; ').replace('return 0; return 1;','return 0;')
T['n4']=s.replace(b,'if (!stub_0049d30c(M)) return 0; if (!M->busy) { '+rest+' } ')
T['n5']=s.replace(b,'int ret = 0; if (stub_0049d30c(M)) { ret = 1; if (!M->busy) { '+rest+' } } return ret; ').replace('return ret; return 1;','return ret;')
T2={}
for k,t in T.items():
    T2[k]=t; T2[k+'b']=t.replace('u8 busy','bool busy'); T2[k+'u']=t.replace('stub_0049d30c(M_* m) { asm(""); return (bool)1','stub_0049d30c(M_* m) { asm(""); return (bool)1')
    T2[k+'c']=T2[k+'b'].replace('int a; Any b; int c, d;','int a; int b; int c, d;').replace('r->b.i','r->b')
fam.sv(0x4a1ff8,T2,3)
