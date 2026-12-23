import cProfile,pstats,sys,os
sys.argv=['x']; sys.path.insert(0,os.environ['S'])
import vl
cProfile.run('vl.job_(int("0053e304",16))',os.environ['S']+'/prof.out')
pstats.Stats(os.environ['S']+'/prof.out').sort_stats('tottime').print_stats(12)
