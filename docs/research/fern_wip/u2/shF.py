import os,sys
from pos import *
import full
F=open(os.environ['S']+'/dl_ffi/'+sys.argv[2]).read() if len(sys.argv)>2 else 0
