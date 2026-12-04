"""Lifetime energy counters (input registers, 0x04, undocumented by LG).

The register locations have been verified against the display of an LG Therma V
R32 monobloc (HM091MR). Other units may not serve them, so only models known to
have these counters opt in.
"""

from __future__ import annotations

from ..data_model import LgComponent, energy_counter


class Energy(LgComponent):
    """Lifetime energy counters, read in one block."""

    register_space = "input"
    register_ranges = ((37, 50),)

    total_energy_usage = energy_counter(
        37,
        description="Total electrical energy used, heating, cooling and hot water",
    )
    """Total electrical energy used, in kWh."""

    heating_energy_usage = energy_counter(
        39,
        description="Electrical energy used for space heating",
    )
    """Electrical energy used for space heating, in kWh."""

    cooling_energy_usage = energy_counter(
        41,
        description="Electrical energy used for space cooling",
    )
    """Electrical energy used for space cooling, in kWh."""

    dhw_energy_usage = energy_counter(
        43,
        description="Electrical energy used for domestic hot water",
    )
    """Electrical energy used for domestic hot water, in kWh."""

    total_heat_production = energy_counter(
        49,
        description="Total heat produced, heating, cooling and hot water",
    )
    """Total heat produced, in kWh."""
