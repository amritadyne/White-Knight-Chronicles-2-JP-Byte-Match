# flip.py FN ADDR FILE [flags]: try flipping every subset (<=3) of the comparisons in upper/insert_index/operator=
import sys; KR9=sys.argv[1:]; sys.argv=['x','1']
import itertools; from swd import *
fn,a,fl=KR9[:3]; s=open(fl).read(); T=bat.target(a); FL=KR9[3:] or ['-O2']
OP={'<':'>','>':'<','<=':'>=','>=':'<=','==':'==','!=':'!='}
reg=[]
for nm in ('static u32 upper(','void insert_index(','operator=('):
    for m in re.finditer(re.escape(nm),s):
        e=s.index('\n    }',m.start()) if s[s.index('{',m.start())+1]=='\n' else s.index('\n',m.start()); reg.append((m.start(),e))
C=[]
for b,e in reg:
    for m in re.finditer(r'(?<=[\( ])([\w\.]+(?:\(\))?|\([a-z0-9]+\)\w+|&o|t\[pos\]) (<=|>=|<|>|==|!=) ([\w\.]+(?:\(\))?|\([a-z0-9]+\)\w+|&o)(?=[\);& ])',s[b:e]): C.append((b+m.start(),b+m.end(),'%s %s %s'%(m[3],OP[m[2]],m[1])))
print(len(C),[s[x:y] for x,y,_ in C])
J=[c for n in (0,1,2,3) for c in itertools.combinations(range(len(C)),n)][:400]
def g(j):
    t=s
    for i in sorted(j,reverse=True): t=t[:C[i][0]]+C[i][2]+t[C[i][1]:]
    r=compf(fn,J.index(j),t,FL)
    if r=='x': return 9999,j
    d=bat.sc(T,r[1])
    if d==0: open(S+'/fam_%sf_000.cpp'%a,'w').write(t)
    return d,j
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,J))
print(a,R[:6])
