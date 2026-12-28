import c59; from c59 import *
T=bat.target('00bf5754')
def flag(t):  # final test: position > count with the position first
    return any(re.match(r'cmplw cr7,r\d+,r27$',x) and t[i+1].startswith('bgt') and 'li r0,0' in t[i+1] for i,x in enumerate(t[:-1]))
def show(mk,G,n=12):
    def g(k):
        s=mk(k)
        if s is None: return None
        r=compf('00bf5754',abs(hash(k))%10**9,s,['-O2']); return None if r=='x' else (not flag(r[1]),bat.sc(T,r[1]),len(r[1]),k)
    with ThreadPoolExecutor(4) as ex: Z=sorted([z for z in ex.map(g,G) if z],key=str)
    print(len(Z),sum(not z[0] for z in Z)); Z.sort(key=lambda z:(z[0],z[1]))
    for z in Z[:n]: print(z)
    return Z
if __name__=='__main__':
    print(flag(T)); G=list(itertools.product(CNT,SG,('-','c','r'),('-','s','s2','w1'),GF,('a','b'))); random.Random(3).shuffle(G); show(src9,G[:400])
