import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/claude-0/s/551377546439/scratchpad/u2/tr4.py').read())
z=open(S+'/dl_ffi/dl_m3.c').read(); i,j=cut(z,'00b9d070')
f=SRC[0][SRC[0].index('void fn_00b9d070('):]
z=(z[:i]+f+z[j:]).replace('extern u32 g_0157f5cc_','extern char* g_0157f5cc_')
# state check after 00b9d384
s=open(S+'/dl_ffi/dl_s0.c').read(); a=s.index('static int chk_small('); d=s[a:]; d=re.sub(r'(?:extern int d\d+;)+\n','',d)
i,j=cut(z,'00b9d384'); z=z[:j]+d+z[j:]
open(S+'/dl_ffi/dl_m4.c','w').write(z)
