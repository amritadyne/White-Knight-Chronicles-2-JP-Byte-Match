import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
from multiprocessing import Pool
s=open('build/heron/uk/00959648.cpp').read(); i=s.index('if (e) {')+8; j=s.index('} } }',i); f=re.search(r'float\* f = [^;]*;',s[i:j]).group(0) if 'float* f' in s[i:j] else ''
print(ns(s),s[i:j]); J=[]; nm='xyz'
def rhs(i,w): return [f'vec_extract(v, {i}) + e->{nm[i]}',f'e->{nm[i]} + vec_extract(v, {i})'][w]
A=['n->g[0]','f[1]','f[2]']
for P in itertools.permutations(range(3)):
  for w in itertools.product((0,1),repeat=3):
    J.append((s[:i]+f' {f} '+' '.join(f'{A[k]} = {rhs(k,w[k])};' for k in P)+s[j:],P,w,0))
    J.append((s[:i]+f' {f} '+' '.join(f'float {nm[k]} = {rhs(k,w[k])};' for k in P)+' '.join(f'{A[k]} = {nm[k]};' for k in range(3))+s[j:],P,w,1))
  for Q in itertools.permutations(range(3)):
    J.append((s[:i]+f' {f} float x, y, z; '+' '.join(f'{nm[k]} = vec_extract(v, {k});' for k in P)+' '.join(f'{A[k]} = {nm[k]} + e->{nm[k]};' for k in Q)+s[j:],P,Q,2))
H2='struct W3 { float a[4]; };'
for P in itertools.permutations(range(3)):
    J.append((s[:i].replace('extern "C" void fn_00959648','static inline float ge(vector float v, int k) { return vec_extract(v, k); }\nextern "C" void fn_00959648')+f' {f} '+' '.join(f'{A[k]} = ge(v, {k}) + e->{nm[k]};' for k in P)+s[j:],P,0,3))
    J.append((s[:i].replace('extern "C" void fn_00959648','struct GV { vector float v; float x() const { return vec_extract(v, 0); } float y() const { return vec_extract(v, 1); } float z() const { return vec_extract(v, 2); } };\nextern "C" void fn_00959648')+f' {f} GV g; g.v = v; '+' '.join(f'{A[k]} = g.{nm[k]}() + e->{nm[k]};' for k in P)+s[j:],P,0,4))
S=Pool(4).map(ns,[j[0] for j in J]); o=sorted(range(len(J)),key=lambda q:S[q]); print([(S[q],)+J[q][1:] for q in o[:6]]); open('build/heron/uk/00959648.cpp','w').write(J[o[0]][0])
