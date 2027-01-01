// SPDX-License-Identifier: GPL-2.0-or-later
// Standalone renderer, not linked to any boot image. No device discovery.
// The caller must independently verify a writable, coherent, actively scanned
// linear 32-bit RGBX/BGRX surface. A reservation alone is never sufficient.
typedef unsigned int u32;
typedef unsigned long long u64;
_Static_assert(sizeof(u32) == 4 && sizeof(void *) == 8, "64-bit host or target");
enum { ACTIVE = 1, LINEAR32 = 2, WRITABLE = 4, COHERENT = 8, LIVE_SCAN = 16,
       CONFIRMED = ACTIVE | LINEAR32 | WRITABLE | COHERENT | LIVE_SCAN };
#define LO 0xfc800000ULL
#define HI 0xff300000ULL
#define SCALE 12u
#define PW (32u * SCALE)
#define PH (12u * SCALE)
static const u32 rows[12] = {
    0x00000000u, 0x00000000u, 0x00107830u, 0x0030cc70u,
    0x0060c030u, 0x10c0dc30u, 0x3980cc30u, 0x1f00cc30u,
    0x0e0078fcu, 0x04000000u, 0x00000000u, 0x00000000u
};

#ifndef HOST_MODEL
#error "Only the desktop simulation is supported"
#endif
// Host builds touch only this simulated array, never a physical pointer.
static u32 simulation[1280 * 2772 + 2];

int guard_draw(u64 base, u64 bytes, u32 stride, u32 width, u32 height, u32 facts)
{
    if (facts != CONFIRMED || base < LO || base >= HI || (base & 3) ||
        bytes > HI - base || (stride & 3) || width < PW || height < PH ||
        (u64)width * 4 > stride || (u64)stride * height > bytes)
        return 0;
    if (bytes > sizeof(simulation) - 8)
        return 0;
    volatile u32 *pixels = simulation + 1;
    const u32 pitch = stride / 4;
    u32 start = ((height - PH) / 2) * pitch + (width - PW) / 2;
    for (u32 y = 0; y < PH; ++y) {
        const u32 bits = rows[y / SCALE];
        for (u32 x = 0; x < PW; ++x) {
            u32 on = (bits >> (31 - x / SCALE)) & 1;
            // Equal red and blue components work for either channel order.
            pixels[start + x] = on ? (x < 14*SCALE ? 0xff42ff42u : 0xffffffffu)
                                   : 0xff101010u;
        }
        start += pitch;
    }
    return 1;
}
