"""Undocumented lifetime energy counters on selected heat-pump models."""

from __future__ import annotations

import pytest
from modbus_connection import IllegalDataAddressError, ModbusTimeoutError
from modbus_connection.mock import MockModbusUnit

from lg_heatpump_modbus import THERMA_V_ENERGY, LgHeatPump

ENERGY_REGISTERS = {
    37: 0x0007,
    38: 0xDD99,
    39: 0x0005,
    40: 0xE671,
    41: 0x0000,
    42: 0x0000,
    43: 0x0001,
    44: 0xF728,
    45: 0x0000,
    46: 0x0000,
    47: 0x0000,
    48: 0x0000,
    49: 0x0019,
    50: 0x6270,
}


async def test_energy_counters_decode_as_kilowatt_hours(
    unit: MockModbusUnit,
) -> None:
    unit.input.update(ENERGY_REGISTERS)
    pump = LgHeatPump(unit, model=THERMA_V_ENERGY)

    await pump.async_update_readings()

    assert pump.energy.total_energy_usage == pytest.approx(515.481)
    assert pump.energy.heating_energy_usage == pytest.approx(386.673)
    assert pump.energy.cooling_energy_usage == 0.0
    assert pump.energy.dhw_energy_usage == pytest.approx(128.808)
    assert pump.energy.total_heat_production == pytest.approx(1663.6)


async def test_a_unit_refusing_energy_counters_keeps_other_readings(
    unit: MockModbusUnit,
) -> None:
    pump = LgHeatPump(unit, model=THERMA_V_ENERGY)
    unit.fail_read(37, IllegalDataAddressError(), register_type="input")

    report = await pump.async_update_readings()

    assert report.updated == ["sensors", "states"]
    assert set(report.failed) == {"energy"}
    assert pump.sensors.outdoor_temperature == -4.2
    assert pump.energy.total_energy_usage is None


async def test_a_silent_energy_block_times_out_without_stopping_other_readings(
    unit: MockModbusUnit,
) -> None:
    pump = LgHeatPump(unit, model=THERMA_V_ENERGY)
    unit.fail_read(37, ModbusTimeoutError(), register_type="input")

    report = await pump.async_update_readings()

    assert report.updated == ["sensors", "states"]
    assert set(report.failed) == {"energy"}
    assert pump.sensors.outdoor_temperature == -4.2
    assert pump.energy.total_energy_usage is None
