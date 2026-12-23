python3 -c "
import pickle,os
H=pickle.load(open(os.environ['S']+'/has.pkl','rb')); from common import load_functions
F=load_functions(); A={a for h,c in H.items() for a in c if F[a]<=2500}
print(' '.join('%08x'%a for a in sorted(A,key=lambda a:F[a])))" > $S/hv.txt
WKC2_JOBS=2 python3 $S/vl.py $(cat $S/hv.txt) > $S/hv.out 2>&1
