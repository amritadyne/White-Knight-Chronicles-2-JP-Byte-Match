import sys,os,random,time;AD=sys.argv[1];SECS=float(sys.argv[2]);SEED=int(sys.argv[3]);NM=sys.argv[4]
sys.argv=['x','1','1']
from vpd import *
B=dict((k,0) for k in AX);B.update({'ufn': 2, 'uc': 5, 'des': 1, 'fil': 2, 'cb': 2, 'grow': 3, 'mid': 2, 'site': 702, 'pwd': 3, 'old': 1, 'con': 1, 'd1': 1}); B.update(eval(os.environ.get('ST','{}')))
B['un']=0;B['pq']=1;B['x1']=0;B['x2']=0;B.update(eval(os.environ.get('ST','{}')))
UN=['T* p; u32 u;','u32 u; T* p;','const T* p; u32 u;']
PQ=[None,'  T* pw = w.p;\n','  T* const pw = w.p;\n','  const T* pw_ = w.p; T* pw = (T*)pw_;\n','  T* pw = base(w);\n']
O='  const T* pw_ = w.p; T* pw = (T*)pw_;\n'
X2=[0,'{ T* const p1 = p; p = ufill(p1, n, tmp); }','{ T* p1 = p; ufilln(p1, n, tmp); p = p1 + n; }','ufilln(p, n, tmp); p += n;','p = ufillw(p, n, tmp);','{ T* const p1 = p; ufilln(p1, n, tmp); p = p1 + n; }','{ const u32 m = n; T* const p1 = p; p = ufill(p1, m, tmp); }','{ T* const p1 = p; T* const p2 = p1 + n; ufilln(p1, n, tmp); p = p2; }','{ T* const p1 = p; p = ufillw(p1, n, tmp); }']
def full(c0):
    c={k:v for k,v in c0.items() if k in AX}
    s=gen(AD,c,'struct %s { u16 a[2]; };') if AD!='00c38a88' else ins(c)
    s=s.replace('struct Ic { T* p;','struct Ic { union { %s };'%UN[c0['un']])
    if PQ[c0['pq']] and O in s: s=s.replace(O,PQ[c0['pq']])
    if c0['x1']:
        s=s.replace('  GV_AI static void ufilln(','  GV_AI static void destroyx(T* a, T* b) { for (; a != b; ++a) a->~T(); }\n  GV_AI static void ufilln(',1)
        s=re.sub(r'destroy\((\w+\(w\)|w\.p|pw) \+ n, l \+ n\)',r'destroyx(\1 + n, l + n)',s)
    if c0['x2'] in (4,8): s=s.replace('  GV_AI static void fill(','  GV_AI static T* ufillw(T* p, u32 n, const T& v) { return ufill(p, n, v); }\n  GV_AI static void fill(',1)
    if c0['x2']: s=s.replace('p = ufill(p, n, tmp);',X2[c0['x2']])
    return s
T=bat.target(AD)
def ev(t):
    i,c=t
    try: r=compf('8insert_nE',i,full(c),['-O2'])
    except Exception as e: return 9999,c
    return (bat.sc(T,r[1])+3*abs(len(r[1])-len(T)) if r!='x' else 9999),c
