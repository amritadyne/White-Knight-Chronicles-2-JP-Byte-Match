"aih(h): every member function of the string header always_inline, but tidy and the destructor"
import re
AI='__attribute__((always_inline)) '
def aih(h):
  o=[];cls=False
  for l in h.split('\n'):
    if re.match(r'(template <class E> )?struct (Al|Tr|Bs|Bv)|template <> struct Tr',l) : cls=True
    if l.startswith('};'): cls=False
    if cls and l.startswith('  ') and not l.startswith('   ') and re.search(r'\) *(const )?\{',l) and not re.search(r'\btidy[a-z]?\(bool|~Bs|tidyc|growt|__asm__|always_inline|copyt',l): l='  '+AI+l[2:]
    elif l.startswith('template <class E> struct Al'): l=l.replace('E* allocate',AI+'E* allocate').replace('void deallocate',AI+'void deallocate')
    o.append(l)
  return '\n'.join(o)
