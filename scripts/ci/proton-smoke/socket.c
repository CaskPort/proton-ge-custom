#define _GNU_SOURCE
#include <sys/socket.h>
#include <sys/un.h>
#include <sys/prctl.h>
#include <unistd.h>
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <gnu/libc-version.h>

/* Positive ordinary libc routes from the prior native witness:
 * AF_UNIX, SOCK_STREAM [| SOCK_CLOEXEC], protocol 0.
 * No other family, direct/compat syscall, interposition, or fallback. */
static int report(const char *phase, int type, int rc, int saved)
{
    int pass=rc>=0;
    printf("UNIX_SOCKET bits=%zu route=libc flags=%s phase=%s errno=%d result=%s\n",
           sizeof(void*)*8,type&SOCK_CLOEXEC?"cloexec":"plain",
           phase,pass?0:saved,pass?"pass":"fail");
    return pass;
}

static int check(int type, const struct sockaddr_un *addr)
{
    int server=-1, client=-1, peer=-1, passed=0, result, saved;
    char sent='Q', received=0;
    server=socket(AF_UNIX,type,0);saved=errno;
    if(!report("listener",type,server,saved)) goto done;
    result=bind(server,(const struct sockaddr*)addr,sizeof(*addr));saved=errno;
    if(!report("bind",type,result,saved)) goto done;
    result=listen(server,1);saved=errno;
    if(!report("listen",type,result,saved)) goto done;
    client=socket(AF_UNIX,type,0);saved=errno;
    if(!report("client",type,client,saved)) goto done;
    result=connect(client,(const struct sockaddr*)addr,sizeof(*addr));saved=errno;
    if(!report("connect",type,result,saved)) goto done;
    peer=accept(server,NULL,NULL);saved=errno;
    if(!report("accept",type,peer,saved)) goto done;
    result=(int)write(client,&sent,1);saved=errno;
    if(!report("write",type,result==1?0:-1,result<0?saved:EIO)) goto done;
    result=(int)read(peer,&received,1);saved=errno;
    if(!report("read",type,result==1 && received==sent?0:-1,result<0?saved:EIO)) goto done;
    passed=1;
done:
    if(peer>=0)close(peer);
    if(client>=0)close(client);
    if(server>=0)close(server);
    unlink(addr->sun_path);
    return passed;
}

int main(void)
{
    struct sockaddr_un addr={.sun_family=AF_UNIX};
    char directory[]="/tmp/proton20-unix-XXXXXX";
    if(!mkdtemp(directory)) return 1;
    if(snprintf(addr.sun_path,sizeof(addr.sun_path),"%s/socket",directory)>=(int)sizeof(addr.sun_path))
    {rmdir(directory);return 1;}
    int seccomp=prctl(PR_GET_SECCOMP,0,0,0,0);
    printf("UNIX_SOCKET_CONTEXT bits=%zu libc=%s seccomp=%d\n",sizeof(void*)*8,
           gnu_get_libc_version(),seccomp);
    if(seccomp!=2) {rmdir(directory);return 1;}
    int plain=check(SOCK_STREAM,&addr);
    int cloexec=check(SOCK_STREAM|SOCK_CLOEXEC,&addr);
    rmdir(directory);
    return plain && cloexec?0:1;
}
