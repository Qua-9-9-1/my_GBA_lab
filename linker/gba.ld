/* Binary format in little-endian, 32-bit ARM */
OUTPUT_FORMAT("elf32-littlearm", "elf32-bigarm", "elf32-littlearm")
OUTPUT_ARCH(arm)

/* Entry point */
ENTRY(_bootstrap)

/* Memory zones declaration */
MEMORY {
    rom (rx) : ORIGIN = 0x080000c0, LENGTH = 32M
}

/* Store the code in the ROM */
SECTIONS {
    .text : {
        KEEP(*(.bootstrap));
        KEEP(*(.text));
    } > rom
}
