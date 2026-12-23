import sys,struct,traceback; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
for s in sys.argv[1:]:
    a=int(s,16); w=struct.unpack(f'>{W["F"][a]//4}I',W['o'].read(a,W['F'][a]))
    try: lift.lift(a,w,W['ar'])
    except Exception: print(s,'\n'.join(traceback.format_exc().split('\n')[-12:]))
