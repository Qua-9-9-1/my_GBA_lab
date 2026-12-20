# GBA Lab - bare-metal ROM build
#
# chain: boot/*.S + src/*.c --(gcc -c)--> build/*.o --(gcc + gba.ld)--> .elf
#        --(objcopy)--> .bin --(cartridge hdr gen)--> .gba

NAME		:= gba_lab
BUILD_DIR	:= build

CROSS		:= arm-none-eabi-
CC		:= $(CROSS)gcc
OBJCOPY		:= $(CROSS)objcopy
PYTHON		?= python
CARTRIDGE	:= $(PYTHON) -m cartridge

LINKER_SCRIPT	:= linker/gba.ld
SRCS_ASM	:= $(wildcard boot/*.S)
SRCS_C		:= src/main.c
OBJS		:= $(SRCS_ASM:%.S=$(BUILD_DIR)/%.o) $(SRCS_C:%.c=$(BUILD_DIR)/%.o)
DEPS		:= $(OBJS:.o=.d)

ELF		:= $(BUILD_DIR)/$(NAME).elf
BIN		:= $(BUILD_DIR)/$(NAME).bin
ROM		:= $(BUILD_DIR)/$(NAME).gba

ARCH_FLAGS	:= -mcpu=arm7tdmi -mlittle-endian
ASFLAGS		:= $(ARCH_FLAGS) -MMD -MP
CFLAGS		:= $(ARCH_FLAGS) -ffreestanding -Wall -Wextra -Iinclude -MMD -MP
LDFLAGS		:= $(ARCH_FLAGS) -nostdlib -T $(LINKER_SCRIPT)

EMU_FLAGS	?= -s

.PHONY: all clean fclean re emu

all: $(ROM)

emu: $(ROM)
	$(CARTRIDGE) emu -r $(ROM) $(EMU_FLAGS)

$(ROM): $(BIN)
	$(CARTRIDGE) hdr gen -b $< -o $@

$(BIN): $(ELF)
	$(OBJCOPY) -O binary $< $@

$(ELF): $(OBJS) $(LINKER_SCRIPT)
	$(CC) $(LDFLAGS) -o $@ $(OBJS)

$(BUILD_DIR)/%.o: %.S
	@mkdir -p $(dir $@)
	$(CC) $(ASFLAGS) -c $< -o $@

$(BUILD_DIR)/%.o: %.c
	@mkdir -p $(dir $@)
	$(CC) $(CFLAGS) -c $< -o $@

clean:
	rm -f $(OBJS) $(DEPS) $(ELF) $(BIN)

fclean: clean
	rm -rf $(BUILD_DIR)

re: fclean
	$(MAKE) all

-include $(DEPS)
