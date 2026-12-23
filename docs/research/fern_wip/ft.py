# ft.py ADDR...: where each Fail was raised (innermost 4 frames)
import sys,struct,traceback; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.path.insert(0,S); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
def i(self,*a):
    Exception.__init__(self,*a); print('  ',a,' <- '.join(f'{f.name}:{f.lineno}' for f in traceback.extract_stack()[-6:-1][::-1]))
lift.Fail.__init__=i
for s in sys.argv[1:]:
    a=int(s,16); print(s); lift.lift(a,struct.unpack(f'>{W["F"][a]//4}I',W['o'].read(a,W['F'][a])),W['ar'])
