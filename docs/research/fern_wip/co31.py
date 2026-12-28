from co30 import *
# where the return block ends up: which jump threads add blocks behind it
OPTM={'_':'','t':'t','m':'m','k':'k','c':'c','l':'l','tm':'tm','tk':'tk','tmk':'tmk','tcl':'tcl','tl':'tl'}
if __name__=='__main__':
  J=[]
  for a in '1u':
   for e in (0,1):
    for o in OPTM:
      for lo in LPS:
        if lo in ('p',): continue
        try: J.append((m25(a,'a','0',e,'uiii',lo,o=OPTM[o],r='J'),a+str(e)+'_'+o+'_'+lo))
        except AssertionError: pass
  print(len(J)); runj2(J,top=26)
