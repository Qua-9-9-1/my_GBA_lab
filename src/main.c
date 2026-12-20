#include "types.h"

static void dclear(void) {
  volatile u16 *hw_lcd_dispcnt_addr = (void *)0x04000000;
  volatile u16 *hw_vram_addr = (void *)0x06000000;

  *hw_lcd_dispcnt_addr = 0x0403;
  for (u32 i = 0; i < 240 * 160; i++)
    hw_vram_addr[i] = 0x001f;
}

int main(void) {
  dclear();
  while (1)
    ;
  return 0;
}
