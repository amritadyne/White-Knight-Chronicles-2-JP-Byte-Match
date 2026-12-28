import re as _r
src=open(__import__('os').environ['S']+'/u2/ps5.py').read().split('R=ev(')[0]; exec(src)
print('T',' ; '.join(t[930:950]))
def g(c):
    i,p=c; b=comp1((7400000+i*10+p%10,V[i]+''.join('extern int d%d;'%k for k in range(p))+'\n'))[1].get('.fn_'+A); o=bat.norm(bat.parse('\n'.join(b)))
    k=[x for x in range(len(o)) if 'stw' in o[x] and ',16(r26)' in o[x]]
    return N[i],p,[' ; '.join(o[x-2:x+13]) for x in k[-2:]]
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(g,[(i,154) for i in range(8,21)]): print(r[0],r[1]); print('   ',r[2][0][:330])
