from h21 import *
M=['-mno-sched-prolog']
E2(x,[fl+M+e.split() for e in ('','-O3','-O1','-Os','-fno-gcse','-fno-inline-functions','-funroll-loops','-mtune=cell','-mcpu=970 -maltivec','-fno-schedule-insns2','-fno-regmove','-frename-registers','-fno-sched-interblock','-fno-sched-spec','-mno-multiple','-fprefetch-loop-arrays','-ftree-vectorize','-fno-tree-pre','-fno-peephole2','-fsched2-use-superblocks','-fno-reorder-blocks','-minsert-sched-nops=0','-msched-costly-dep=no','-msched-costly-dep=all','-mwarn-altivec-long')])
