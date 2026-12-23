exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import itertools
s=rd(0x44e36c); T={'0':s}
i=s.index('r->list = 0;'); j=s.index('void* h',i)
for un in (0,1,2):
  h=s
  if un: h=h.replace('It* list; };','union { It* list; int li; }; };')
  if un==2: h=h.replace('struct Rec { int a;','struct Rec { union { int a; float fa; };')
  i=h.index('r->list = 0;'); j=h.index('void* h',i)
  for p in itertools.permutations(('r->list = 0;' if not un else 'r->li = 0;','r->i = 0;','r->a = j;')):
    T[str(un)+' '.join(p)]=h[:i]+' '.join(p)+' '+h[j:]
print(s[s.index('void* h = fn'):][:0],fam.sv(0x44e36c,T,2))
