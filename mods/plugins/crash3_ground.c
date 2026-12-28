/* Fill ground gaps. The level's sort lists say, for each point of the camera path, which polygons of the scenery to draw and, for a four-sided
 * one, which of its two halves (bits 0x0800 and 0x1000 of the polygon number). Far away a half that is left out shows as a thin black strip.
 * With this mod a four-sided polygon the list asks for in part is drawn whole. The list itself is not changed: only the register the three
 * scenery renderers test, just before the test. Off unless the player turns the mod on. */
#include "cpu_state.h"
#include "mod_plugins.h"

static void whole_quad(struct CPUState* cpu, uint32_t address)
{
    (void)address;
    const uint32_t half = cpu->gpr[11] & 0x1800u;       /* $t3 holds the polygon number; 0 = a triangle */
    if (half != 0u && half != 0x1800u) {
        cpu->gpr[11] |= 0x1800u;
        psx_mod_counter_add("crash3.ground.halves", 1u);
    }
}

PSX_MOD_CONSTRUCTOR(crash3_register_ground)
{
    static const uint32_t sites[] = { 0x800411D4u, 0x800417C4u, 0x80041A48u };
    for (unsigned i = 0; i < sizeof sites / sizeof sites[0]; ++i)
        (void)psx_mod_register_instruction_plugin("crash3.ground", sites[i], 0x316B1800u /* andi t3,t3,0x1800 */, whole_quad);
}
