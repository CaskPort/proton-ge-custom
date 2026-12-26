#define _GNU_SOURCE
#include <sys/socket.h>
#include <sys/syscall.h>
#include <sys/prctl.h>
#include <unistd.h>
#include <errno.h>
#include <stdio.h>
#include <string.h>
#ifndef AF_ALG
#define AF_ALG 38 /* Linux UAPI address family; no algorithm is bound or used. */
#endif

static int check_result(int expect_allow, int fd, int saved)
{
    if(fd>=0)close(fd);
    return expect_allow ? fd>=0 : fd<0 && (saved==EACCES || saved==EPERM);
}

static int report(const char *route,int family,int type,int fd,int saved)
{
    int pass=check_result(family==AF_UNIX,fd,saved);
    printf("SOCKET_SECURITY_GATE bits=%zu route=%s family=%s type=%s errno=%d result=%s\n",
           sizeof(void*)*8,route,family==AF_UNIX?"unix":"alg",type&SOCK_CLOEXEC?"cloexec":"plain",
           fd>=0?0:saved,pass?"pass":"fail");
    return pass;
}

int main(int argc,char **argv)
{
    if(argc==2 && !strcmp(argv[1],"--selftest"))
    {
        int fds[2];
        if(pipe(fds)<0)return 1;
        int positive=check_result(1,fds[0],0);
        int forbidden_created=check_result(0,fds[1],0);
        if(positive && !forbidden_created && !check_result(1,-1,0) && !check_result(1,-1,ENOSYS) &&
           check_result(0,-1,EACCES) && check_result(0,-1,EPERM) &&
           !check_result(0,-1,ENOSYS) && !check_result(0,-1,EAFNOSUPPORT))
        {puts("socket gate result-classifier controls pass");return 0;}
        return 1;
    }
    int passed=1;
    if(prctl(PR_GET_SECCOMP,0,0,0,0)!=2){puts("SECCOMP_FILTER_MISSING");return 1;}
    const int families[]={AF_UNIX,AF_UNIX,AF_ALG};
    const int types[]={SOCK_STREAM,SOCK_STREAM|SOCK_CLOEXEC,SOCK_SEQPACKET};
    const int n=sizeof(families)/sizeof(families[0]);
    for(int i=0;i<n;i++)
    {
        int family=families[i],type=types[i];
        int fd=socket(family,type,0),e=errno;
        passed &= report("libc",family,type,fd,e);
#ifdef SYS_socket
        fd=(int)syscall(SYS_socket,family,type,0);e=errno;
        passed &= report("direct",family,type,fd,e);
#else
#error SYS_socket required for x86 diagnostic
#endif
#if defined(__i386__)
#ifndef SYS_socketcall
#error SYS_socketcall required for i386 diagnostic
#endif
        unsigned long args[]={family,type,0};
        fd=(int)syscall(SYS_socketcall,1,args);e=errno;
        passed &= report("socketcall",family,type,fd,e);
#endif
    }
    return passed?0:1;
}
