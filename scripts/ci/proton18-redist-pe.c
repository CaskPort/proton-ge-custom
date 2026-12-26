#include <windows.h>
#include <stdio.h>
#include <string.h>

int main(int argc,char **argv)
{
    if(argc!=2 || strlen(argv[1])>80 || !GetCurrentProcessId())return 3;
    HANDLE event=CreateEventW(NULL,FALSE,FALSE,NULL);
    if(!event || !SetEvent(event) || WaitForSingleObject(event,1000)!=WAIT_OBJECT_0)return 4;
    if(!CloseHandle(event))return 5;
    printf("PROTON18_PE_BITS=%u TOKEN=%s\n",(unsigned)(sizeof(void*)*8),argv[1]);
    return fflush(stdout)==0?0:6;
}
