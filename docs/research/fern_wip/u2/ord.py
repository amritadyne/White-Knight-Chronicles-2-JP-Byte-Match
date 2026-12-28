import sys; sys.argv=['x','1']
import f20; from f20 import *
h=mk('002063b8'); T=bat.target('002063b8')
def of(k,n):
    s=h(k); r=compf('002063b8',n,s,['-O2']) if s else 'x'
    return 'x' if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),[re.search(r'\d+$',x)[0] for x in r[1] if re.match(r'addi r3,r1,1\d\d$',x)])
if __name__=='__main__':
    print('T',[x for x in T if x.startswith('addi r3,r1,1')])
    J=[(ai,sl) for ai in (1,0) for sl in SL]
    def g(j):
        k=('b3','m4','nc','-',('z','-','-'),'-','nx','-','rq','u32','v','-','gnr',j[1],'r','f','kr','b'); s=h(k)
        if s and not j[0]: s=s.replace('__attribute__((always_inline)) int init','int init')
        if not s: return j,'n'
        r=compf('002063b8',J.index(j),s,['-O2']); return j,'x' if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),[re.search(r'\d+$',x)[0] for x in r[1] if re.match(r'addi r3,r1,1\d\d$',x)])
    with ThreadPoolExecutor(4) as ex:
        for z in ex.map(g,J): print(*z)
