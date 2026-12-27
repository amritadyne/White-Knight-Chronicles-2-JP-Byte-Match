import sys,os,bat
S=os.environ['S']
for a in sys.argv[1:]:
    s=open(S+'/keep/cv_%s.cpp'%a).read()
    for fl in (['-O2'],['-O3'],['-O3','-fno-strict-aliasing','-fno-exceptions']):
        r,D=bat.score(a,[s],fl=fl); print('=====',a,r,fl)
        if r[0]<30: bat.show(a,D[0],700); break
    print(s[-int(os.environ.get('Z','900')):])
