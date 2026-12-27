# mk.py OUT < body : batch from the m13 head plus SPL/IQ helpers
import os,sys; S=os.environ['S']; s=open(S+'/m13.py').read()
i=s.index("\nF('00ca8180'"); j=s.index("if __name__")
g=lambda n:[l for l in s.split('\n') if l.startswith(n+"='")][0]
open(sys.argv[1],'w').write(s[:i]+'\n'+g('SPL')+'\n'+g('IQ')+'\n'+sys.stdin.read()+s[j:])
