import bat,time,os
T=bat.target('00ad404c'); print(len(T),T[:4],T[-2:])
import og2; L=[x[1] for x in og2.F['00ad404c']]; t=time.time(); bat.sweep_('00ad404c',L,300); print(time.time()-t)
bat.sweep_('00ad536c',[open(os.environ['S']+'/hkok/00ad536c.cpp').read()],300)
