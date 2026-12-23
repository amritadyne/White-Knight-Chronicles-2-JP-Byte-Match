# lift all functions listed in IN (failall format) with status filter; print reasons now
import sys,struct,collections,multiprocessing; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lift, lab
def one(a):
    W=lab.W; lift.WHY=collections.Counter()
    w=struct.unpack(f'>{W["F"][a]//4}I',W['o'].read(a,W['F'][a]))
    try: r=lift.lift(a,w,W['ar'])
    except Exception as e: return a,'EXC '+repr(e)[:50]
    return a,'OK' if r else next(iter(lift.WHY),'none')
if __name__=='__main__':
    sel={}
    for l in open(sys.argv[1]):
        p=l.split(' ',3)
        if eval(sys.argv[2],{'st':p[2],'why':p[3].strip(),'size':int(p[1])}): sel[int(p[0],16)]=(int(p[1]),p[3].strip())
    out=open(sys.argv[3],'w'); c=collections.Counter()
    with multiprocessing.Pool(4,initializer=lab.init) as p:
        for a,w in p.imap(one,sel,chunksize=8): c[w]+=1; out.write(f'{a:08x} {sel[a][0]} {w}\n')
    for k,v in c.most_common(22): print(v,k)
