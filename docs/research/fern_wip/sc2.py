import os,sys,bat
S=os.environ['S']
for a in open(S+'/todo_mix.txt').read().split():
    s=open(S+'/best/%s.cpp'%a).read(); o=[]
    for fl in (['-O2'],['-O3'],['-O2','-fno-exceptions'],['-O3','-fno-strict-aliasing','-fno-exceptions']):
        try: o.append((bat.score(a,[s],fl=fl)[0][0],' '.join(fl)))
        except Exception as e: pass
    if o: m=min(o); print(a,m[0],m[1],flush=True)
