#define _GNU_SOURCE
#include <sys/socket.h>
#include <sys/syscall.h>
#include <sys/prctl.h>
#include <unistd.h>
#include <errno.h>
#include <stdio.h>
#include <features.h>
#include <gnu/libc-version.h>
#include <dlfcn.h>

/* Diagnostic only: exact flags from ntdll/unix/server.c server_connect. */
static int direct_socket(int type)
{
#ifdef SYS_socket
    return (int)syscall(SYS_socket, AF_UNIX, type, 0);
#else
    errno = ENOSYS;
    return -1;
#endif
}
#ifdef SYS_socketcall
static int compat_socket(int type)
{
    unsigned long args[] = { AF_UNIX, (unsigned long)type, 0 };
    return (int)syscall(SYS_socketcall, 1, args);
}
#endif
static int result_errno(int fd, int saved)
{
    if (fd >= 0) { close(fd); return 0; }
    return saved;
}
#ifndef INTERPOSE
int main(void)
{
    const int types[] = { SOCK_STREAM, SOCK_STREAM | SOCK_CLOEXEC };
    printf("NATIVE_SOCKET_CONTEXT bits=%zu libc=%s seccomp=%d\n", sizeof(void*)*8,
           gnu_get_libc_version(), prctl(PR_GET_SECCOMP,0,0,0,0));
    for (unsigned int i=0;i<sizeof(types)/sizeof(types[0]);i++)
    {
        int fd=socket(AF_UNIX, types[i], 0); int e=errno;
        printf("NATIVE_SOCKET flags=%s route=libc errno=%d\n",i?"cloexec":"plain",result_errno(fd,e));
        fd=direct_socket(types[i]); e=errno;
#ifdef SYS_socket
        printf("NATIVE_SOCKET flags=%s route=direct errno=%d nr=%ld\n",i?"cloexec":"plain",result_errno(fd,e),(long)SYS_socket);
#else
        printf("NATIVE_SOCKET flags=%s route=direct unavailable\n",i?"cloexec":"plain");
#endif
#ifdef SYS_socketcall
        fd=compat_socket(types[i]); e=errno;
        printf("NATIVE_SOCKET flags=%s route=socketcall errno=%d nr=%ld\n",i?"cloexec":"plain",result_errno(fd,e),(long)SYS_socketcall);
#else
        printf("NATIVE_SOCKET flags=%s route=socketcall unavailable\n",i?"cloexec":"plain");
#endif
    }
    return 0;
}
#else
int socket(int domain, int type, int protocol)
{
    int (*real_socket)(int,int,int)=dlsym(RTLD_NEXT,"socket");
    if (!real_socket) { errno=ENOSYS; return -1; }
    int ret=real_socket(domain,type,protocol); int saved=errno;
    /* Never substitute probe result for Wine's call. Only inspect ENOSYS
       from the exact plain AF_UNIX socket, then restore original errno. */
    if (domain==AF_UNIX && type==SOCK_STREAM && protocol==0 && ret<0 && saved==ENOSYS)
    {
        int fd=direct_socket(type); int e=errno;
        int direct_errno=result_errno(fd,e);
        int compat_errno=-1;
#ifdef SYS_socketcall
        fd=compat_socket(type);e=errno;compat_errno=result_errno(fd,e);
#endif
        Dl_info caller={0},impl={0};
        const char *caller_kind="other",*impl_kind="other";
        if (dladdr(__builtin_return_address(0),&caller) && caller.dli_fname)
        {
            const char *s=caller.dli_fname;
            for(const char *p=s;*p;p++) if(*p=='/')s=p+1;
            if (!__builtin_strcmp(s,"ntdll.so"))caller_kind="ntdll";
        }
        if (dladdr(real_socket,&impl) && impl.dli_fname)
        {
            const char *s=impl.dli_fname;
            for(const char *p=s;*p;p++) if(*p=='/')s=p+1;
            if (!__builtin_strcmp(s,"libc.so.6"))impl_kind="libc";
        }
        char line[256];
        int n=snprintf(line,sizeof(line),"SOCKET_INTERPOSE bits=%zu caller=%s impl=%s original=%d direct=%d socketcall=%d seccomp=%d\n",
            sizeof(void*)*8,caller_kind,impl_kind,saved,direct_errno,compat_errno,prctl(PR_GET_SECCOMP,0,0,0,0));
        if(n>0 && (size_t)n<sizeof(line)) (void)write(STDERR_FILENO,line,(size_t)n);
    }
    errno=saved;
    return ret;
}
#endif
