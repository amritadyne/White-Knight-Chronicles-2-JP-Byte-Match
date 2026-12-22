// Squirrel 2.2.3, ALTERED for this decompilation: reconstructed from release 2.2.4
// (licence: include/squirrel/COPYRIGHT). Changes are described in include/squirrel/README.md.
/*
	see copyright notice in squirrel.h
*/
#include "squirrel/sqpcheader.h"
struct SQMemStat { SQInteger blocks; SQInteger bytes; };
extern SQMemStat _sq_mem_stat;
void *sq_vm_malloc(SQUnsignedInteger size)
{
	void *p = malloc(size);
	if(p) {
		_sq_mem_stat.blocks++;
		_sq_mem_stat.bytes += size;
	}
	return p;
}

void *sq_vm_realloc(void *p, SQUnsignedInteger oldsize, SQUnsignedInteger size)
{
	void *n = realloc(p, size);
	if(p) {
		if(size) { _sq_mem_stat.bytes -= oldsize; _sq_mem_stat.bytes += size; }
		else _sq_mem_stat.blocks--;
	}
	else {
		_sq_mem_stat.blocks++;
		_sq_mem_stat.bytes += size;
	}
	return n;
}

void sq_vm_free(void *p, SQUnsignedInteger size)
{
	if(p) {
		_sq_mem_stat.blocks--;
		_sq_mem_stat.bytes -= size;
	}
	free(p);
}
