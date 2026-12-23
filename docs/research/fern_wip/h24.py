import pickle,os
from h21 import *
r=pickle.load(open(os.environ['S']+'/vl.pkl1','rb')); a=0xe896cc; y=r[a,'1_lib'][1]
fl=P.flags_at(a); print(fl)
E2(y,[fl+e.split() for e in ('','-mno-sched-prolog','-O3','-fstrict-aliasing','-fexceptions','-g','-fno-schedule-insns','-fno-schedule-insns2','-fno-threadsafe-statics','-fno-tree-sra','-mno-sched-prolog -fexceptions','-fstack-protector','-fprofile-generate','-fno-delayed-branch','-fno-optimize-sibling-calls')],a)
