.text
.global _bootstrap
 
_bootstrap:
    @ 1. Poweron the screen : mode 3 + BG2
    ldr  r0, =reg_dispcnt_addr
    ldr  r0, [r0]
    ldr  r2, =reg_dispcnt_config
    ldr  r2, [r2]
    strh r2, [r0]
 
    @ 2. Fill the VRAM with red
    ldr  r0, =vram_addr
    ldr  r0, [r0]
    mov  r1, #31
    ldr  r3, =240*160

fill_loop:
    strh r1, [r0], #2
    subs r3, r3, #1
    bne  fill_loop
 
    @ 3. Block the CPU
death_loop:
    b    death_loop
 
.balign 4
vram_addr:          .word 0x06000000
reg_dispcnt_addr:   .word 0x04000000
reg_dispcnt_config: .word 0x0403