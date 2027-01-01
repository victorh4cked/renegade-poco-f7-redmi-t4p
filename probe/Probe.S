// AArch64 UEFI application. Validate headers and return to the caller.
// No service calls, timer access, stack, stores, or device enumeration.
.text
.globl EfiMain
EfiMain:
    cbz x0, invalid
    cbz x1, invalid
    ldr x2, [x1]
    adr x3, signatures
    ldr x4, [x3]
    cmp x2, x4
    b.ne invalid
    ldr w2, [x1, #12]
    cmp w2, #120
    b.lo invalid
    ldr x5, [x1, #96]
    cbz x5, invalid
    ldr x2, [x5]
    ldr x4, [x3, #8]
    cmp x2, x4
    b.ne invalid
    mov x0, xzr
    ret
invalid:
    mov x0, #2
    movk x0, #0x8000, lsl #48
    ret
.balign 8
signatures:
    .ascii "IBI SYST"
    .ascii "BOOTSERV"
