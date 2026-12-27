# show tryd diff for keep files: td.py ADDR...
import sys,os,tryd,glob
S=os.environ['S']; fl=os.environ.get('FL','-O3').split()
for a in sys.argv[1:]:
    c=[S+'/keep/qz_%s.cpp'%a]+sorted(glob.glob(S+'/tym/p*_%s.cpp'%a),key=lambda p:int(p.split('/p')[-1].split('_')[0]))[:1]
    c=[x for x in c if os.path.exists(x)]
    r=tryd.score(a,[open(x).read() for x in c],fl); i=min(range(len(c)),key=lambda i:r[i][0]); print('=====',a,[x[0] for x in r],c[i]); print('; '.join(r[i][1])[:int(os.environ.get('W','1500'))])
