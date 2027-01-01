// Native PC test only. Separate from the freestanding ARM64 object.
#define HOST_MODEL
#include "guard_display.c"
#include <stdio.h>
#define CHECK(x) do { if (!(x)) return __LINE__; } while (0)
#define N (sizeof(simulation)/sizeof(simulation[0]))
#define CANARY 0x5a5a5a5au
int main(void)
{
    for (u32 i=0; i<N; ++i) simulation[i]=CANARY;
    const u64 bytes=4096*768;
    for (u32 f=0; f<CONFIRMED; ++f)
        CHECK(!guard_draw(LO,bytes,4096,961,768,f));
    CHECK(!guard_draw(LO-4,bytes,4096,961,768,CONFIRMED));
    CHECK(!guard_draw(LO+1,bytes,4096,961,768,CONFIRMED));
    CHECK(!guard_draw(HI-bytes+4,bytes,4096,961,768,CONFIRMED));
    CHECK(!guard_draw(LO,~0ULL,4096,961,768,CONFIRMED));
    CHECK(!guard_draw(LO,bytes-1,4096,961,768,CONFIRMED));
    CHECK(!guard_draw(LO,bytes,4095,961,768,CONFIRMED));
    CHECK(!guard_draw(LO,bytes,4096,1025,768,CONFIRMED));
    CHECK(!guard_draw(LO,bytes,4096,~0u,768,CONFIRMED));
    CHECK(!guard_draw(LO,bytes,4096,961,~0u,CONFIRMED));
    CHECK(!guard_draw(LO,bytes,4096,PW-1,768,CONFIRMED));
    CHECK(!guard_draw(LO,bytes,4096,961,PH-1,CONFIRMED));
    for (u32 i=0; i<N; ++i) CHECK(simulation[i]==CANARY);
    CHECK(guard_draw(HI-bytes,bytes,4096,961,768,CONFIRMED));
    CHECK(simulation[0]==CANARY && simulation[1+1024*768]==CANARY);
    for (u32 y=0;y<768;y++) {
        for (u32 x=0;x<1024;x++) {
            u32 v=simulation[1+y*1024+x];
            if (x<288 || x>=672 || y<312 || y>=456) {
                CHECK(v==CANARY);
            } else {
                CHECK(v==0xff42ff42u || v==0xffffffffu || v==0xff101010u);
                if ((y-312)%12==0 && (x-288)%12==0)
                    putchar(v==0xff101010u ? '.' : v==0xffffffffu ? 'W' : 'G');
            }
        }
        if (y>=312 && y<456 && (y-312)%12==0) putchar('\n');
    }
    // Observed Android client geometry, not evidence for UEFI scanout.
    for (u32 i=0; i<N; ++i) simulation[i]=CANARY;
    CHECK(!guard_draw(LO,0x800000,5120,1280,2772,CONFIRMED));
    CHECK(!guard_draw(LO,5120*2772,5120,1280,2772,CONFIRMED ^ LIVE_SCAN));
    for (u32 i=0; i<N; ++i) CHECK(simulation[i]==CANARY);
    CHECK(guard_draw(LO,5120*2772,5120,1280,2772,CONFIRMED));
    CHECK(simulation[0]==CANARY && simulation[N-1]==CANARY);
    for (u32 y=0;y<2772;y++)
        for (u32 x=0;x<1280;x++) {
            u32 v=simulation[1+y*1280+x];
            if (x<448 || x>=832 || y<1314 || y>=1458)
                CHECK(v==CANARY);
            else
                CHECK(v==0xff42ff42u || v==0xffffffffu || v==0xff101010u);
        }
    return 0;
}
