import cProfile,pstats,sys,os,struct
sys.argv=['x']; sys.path.insert(0,os.environ['S'])
import vl
from common import *
A=[a for a,n in vl.F.items() if 2000<n<2600][::160][:14]
cProfile.run('[vl.job(a) for a in A]','/tmp/claude-0/s/551377546439/scratchpad/prof.out')
pstats.Stats('/tmp/claude-0/s/551377546439/scratchpad/prof.out').sort_stats('cumtime').print_stats(22)
