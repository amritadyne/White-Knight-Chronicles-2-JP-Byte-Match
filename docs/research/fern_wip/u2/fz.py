# fz.py SECS SEED ADDR [k=v]: one climber for every member: base axes + search forms + wrapper depths
import sys; IR9=sys.argv[1:]; sys.argv=['x','1']
import fx,fr,f15,fg,glob; from fx import *; from wrl import *
def setup(a):
    if a in CFG: return mk(a),AX2,a
    if a in fr.CF: return fr.frq(a),fr.AXR,'00bd4e7c'
    if a=='001c15a0': return f15.f15q,f15.AX15,a
    if a in fg.VTG: fg.CUR[0]=a; return grow_src,AXG,'00bd4e7c'
    q=mkv(a)
    if os.environ.get('REL'): q0=q; q=lambda k:(q0(k) or '').replace('reset(base++)','reset(&base[i])') or None
    return q,AXV,'00bd4e7c'
if __name__=='__main__':
    a=IR9[2]; f,ax,nm=setup(a); R3=[dict.fromkeys(range(len(x))) for x in (MS,ES,IS)]; W=[dict.fromkeys(v) for v in AXW.values()]; n=len(ax); K=[]
    for p in (a,a+'x',a+'z'):
        q=S+'/b5_%s.txt'%p
        if os.path.exists(q):
            for l in open(q):
                k=ast.literal_eval(l)
                if len(k)>=n: k=k+(0,)*(n+9-len(k)); K.append(k)
    rnd=random.Random(int(IR9[1])); ST=K[:20]+K[-20:]
    for k in K[:30]+K[-30:]:
        for _ in range(5): ST.append(k[:-6]+tuple(rnd.choice(v) for v in AXW.values()))
    T0=bat.target; bat.target=lambda x:T0(x[:8])
    climb5(a+'z',nm,wrap(ext(f)),ax+R3+W,ST,float(IR9[0]),seed=int(IR9[1]))
