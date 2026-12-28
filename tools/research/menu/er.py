"""er.py [ADDR...]: drafts whose original ends in `clrldi r3,rN,57..63` return a narrow enum; try that return type."""
import sys,os,re
exec(open('build/heron/sig.py').read().split("if __name__")[0])
L=dict((b[:8],b) for b in open('build/heron/LLall.txt').read().split('== '))
def one(j):
    a,p=j; t=open(p).read(); b0=sc(t); best=t; b=b0
    m=re.search(r'\b(int|u32|bool|u8|s32|u16)\s+(fn_(?:%s|@A))\('%a,t)
    ks=[t]
    if not m or b0 in (0,9.0): return a,b0,b0
    i=t.index('{',m.end()); body=t[i:]
    for n in range(1,8):
        for u in (0,1):
            en='enum Rt__ { RT0__, RT1__ = %d }; '%((1<<n)-1)
            hd=t[:m.start()]+'Rt__ '+m.group(2)+t[m.end(2):i]
            v=hd+re.sub(r'\breturn ([^;]+);',r'return (Rt__)(\1);',body)
            # insert the enum before the first struct/extern after the includes
            k=v.rfind('#include'); k=v.index('\n',k)+1
            v=v[:k]+en+v[k:]
            z=sc(v)
            if z<b-1e-6: b=z; best=v
            break
    if b<b0: open('build/heron/uk/%s.cpp'%a,'w').write(best)
    if b==0: open('build/try/ti/done/%s.cpp'%a,'w').write(best)
    return a,b0,b
if __name__=='__main__':
    W=set(sys.argv[1:]); J=[]
    pat=re.compile(r'(clrldi r3,r\d+,(5[7-9]|6[0-3])|rlwinm r3,r3,0,\d+,\d+|zxw r3,r\d+,(2[5-9]|3[01]))$',re.M)
    for l in open('/tmp/claude-0/allsc.txt'):
        f=l.split()
        a=f[1]
        if float(f[0])<9 and (a in W if W else (a in L and pat.search(L[a]))) and not os.path.exists('build/try/ti/done/%s.cpp'%a):
            p='build/heron/uk/%s.cpp'%a
            J.append((a,f[3]))
    with Pool(int(os.environ.get('N','3'))) as p:
        for r in p.imap_unordered(one,J):
            if r[2]<r[1]: print('%s %.3f -> %.3f'%r,flush=True)
    print('done',len(J))
