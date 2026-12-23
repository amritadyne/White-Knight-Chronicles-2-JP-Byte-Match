import sys,struct,re,time,signal,traceback; sys.path.insert(0,'tools'); from common import *; import lift
F=load_functions(); o=Original(); ar=lift.arity_finder(o,F); T=[]
def h(*a): raise KeyboardInterrupt
signal.signal(signal.SIGALRM,h)
for l in list(open(sys.argv[1]))[::int(sys.argv[2])]:
    a=int(l[:8],16); t=time.time(); signal.alarm(8)
    try: r=lift.lift(a,struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])),ar)
    except KeyboardInterrupt: print('%08x'%a,F[a],'HANG',' '.join(f'{x.name}:{x.lineno}' for x in traceback.extract_tb(sys.exc_info()[2])[-6:]))
    signal.alarm(0); T.append((time.time()-t,'%08x'%a,F[a]))
T.sort(reverse=True); print(sum(x[0] for x in T),len(T),T[:5])
