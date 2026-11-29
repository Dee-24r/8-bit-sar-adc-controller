# SPDX-FileCopyrightText: © 2026 Dee-24r
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0

    for target in range(256):
        await FallingEdge(dut.clk)
        dut.ui_in.value = 0
        dut.rst_n.value = 0
        await ClockCycles(dut.clk, 2)

        await FallingEdge(dut.clk)
        dut.rst_n.value = 1
        dut.ui_in.value = 0b01
        await FallingEdge(dut.clk)
        
        assert int(dut.uio_oe.value) == 0b00000001

        for _ in range(30):
            trial_code = int(dut.uo_out.value)

            if int(dut.uio_out.value) & 1:
                assert trial_code == target, f"Expected {target}, got {trial_code}"
                break

            dut.ui_in.value = int(target >= trial_code) << 1
            await FallingEdge(dut.clk)

        else:
            assert False, "DONE did not go high within 30 clocks"

    dut._log.info("All 256 conversion codes passed")