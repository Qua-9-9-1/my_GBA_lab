.section .bootstrap, "ax"
.global _bootstrap

_bootstrap:
    @ 1. Setup the stack at the end of the on-chip WRAM
    ldr  r13, =hw_wram_stack_addr
    ldr  r13, [r13]

    @ 2. Call the C entry point (lr = death_loop)
    bl   main

    @ 3. main() returned: block the CPU
death_loop:
    b    death_loop

.balign 4
hw_wram_stack_addr: .word 0x03007f00
