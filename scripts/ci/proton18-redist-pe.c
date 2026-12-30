#include <windows.h>
#include <stdio.h>
#include <string.h>

/* stdout is diagnostic only: Proton's steam/umu helpers create a new
 * console for a console PE. The exclusive, flushed file is independent. */
int main(int argc,char **argv)
{
    char witness[160];
    int length;
    DWORD written=0;
    if(argc!=3 || strlen(argv[1])>80 || !GetCurrentProcessId())return 3;
    if(strcmp(argv[2],"C:\\proton18-probe.txt") &&
       strcmp(argv[2],"C:\\proton18-direct.txt"))return 3;
    HANDLE event=CreateEventW(NULL,FALSE,FALSE,NULL);
    if(!event || !SetEvent(event) || WaitForSingleObject(event,1000)!=WAIT_OBJECT_0)return 4;
    if(!CloseHandle(event))return 5;
    length=snprintf(witness,sizeof(witness),"PROTON18_PE_BITS=%u TOKEN=%s\n",(unsigned)(sizeof(void*)*8),argv[1]);
    if(length<=0 || (size_t)length>=sizeof(witness))return 6;
    HANDLE file=CreateFileA(argv[2],GENERIC_WRITE,0,NULL,CREATE_NEW,FILE_ATTRIBUTE_NORMAL,NULL);
    if(file==INVALID_HANDLE_VALUE)return 7;
    if(!WriteFile(file,witness,(DWORD)length,&written,NULL) || written!=(DWORD)length || !FlushFileBuffers(file))
    {
        CloseHandle(file);
        return 8;
    }
    if(!CloseHandle(file))return 9;
    /* stdout need not be inherited by the Steam or UMU console process. */
    fputs(witness,stdout);
    fflush(stdout);
    return 0;
}
