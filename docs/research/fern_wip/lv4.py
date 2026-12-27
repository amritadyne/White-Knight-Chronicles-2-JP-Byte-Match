from lv import *
for a in (0xf25508,0xc94d4c):
    try: 
        for e in events(a): print(e if e[0]=='class' else (e[0],hex(e[1]),dict(list(e[2].items())[:9]),len(e[2])))
    except Exception as x: print(repr(x))
