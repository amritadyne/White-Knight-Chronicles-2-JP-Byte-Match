import os,re,subprocess
S=os.environ['S']; z=open(S+'/dl_ffi/dl_mC.c').read()
z=z[z.index('#include "wkc2_dlmalloc.h"'):]
z=z.replace(' extern const char g_msg_[57] __attribute__((aligned(8)));','')
C={'static struct malloc_params g_015526d0_;':'/* Shared by all spaces. Static, as in the original: no pointer can reach it, so its members stay in registers. */\n',
'msegmentptr fn_00b9c634(':'/* --- Checks: 1 on failure --- */\n',
'void fn_00b9cfbc(void) {':'/* --- Set-up and locking --- */\n',
'static inline int sc403(':'/* System calls, with every argument register as an output (the shape of the SDK\'s macros). */\n',
'void fn_00ba0d44(':'/* Sets the space that malloc grows through system calls, and warns when little memory is left. */\n',
'void fn_00b9d070(':'/* Appends a record of one call, with the stack, to the trace buffer. */\n',
'static int chk_small(':'/* --- Whole-space checks --- */\n',
'static size_t release_unused_segments(':'/* --- Allocation --- */\n',
'void* fn_00ba0988(':'/* Realloc with an alignment. Not exact yet: one move is two instructions early. */\n'}
for k,c in C.items(): assert z.count('\n'+k)>=1,k; i=z.rindex('\n'+k)+1; z=z[:i]+c+z[i:]
f=subprocess.run(['clang-format','--style=file:'+S+'/dl_ffi/cf.txt','--assume-filename=x.c'],input=z,capture_output=True,text=True).stdout
f=re.sub(r'(?m)^(\})\n(?=\S)',r'\1\n\n',f); f=re.sub(r'\n{3,}','\n\n',f)
H='''/* The allocator: dlmalloc 2.8.3 by Doug Lea, which its author released to the public domain
   (http://creativecommons.org/licenses/publicdomain), with the changes of this build: the check functions
   return 1 on failure, every call ends in a trace record, and more memory comes from the system.

   Included by src/game/dlmalloc.c and src/game/dlmalloc_malloc.c. GCC 4.1 visits variables in the order of
   their declaration numbers, so in the big functions the number of declarations in the whole file decides
   registers and block order. The original included headers we don't have; each source stands in for them
   with as many unused declarations as its functions need. */
'''
open(S+'/dl_ffi/wkc2_dlmalloc_body.h','w').write(H+f)
