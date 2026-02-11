# Copyright 2025 The tmp102_temp Authors
#
# Use of this source code is governed by an MIT-style
# license that can be found in the LICENSE file or at
# https://opensource.org/licenses/MIT.
"""TMP102 I2C Driver - Low-power digital temperature sensor."""

import random


class FakeTMP102Driver:
    """Fake driver generating random temperature without I2C hardware."""

    def __init__(self, **kwargs):
        """Initialize fake driver (no hardware needed)."""

    def read_temperature(self):
        """Return temperature in degrees Celsius."""
        return 25.0 + random.gauss(0.0, 0.3)

    def close(self):
        """Release resources (no-op for fake driver)."""


class TMP102Driver:
    """Low-level I2C driver for Texas Instruments TMP102."""

    # ── Register Map ──────────────────────────────────────────
    REG_TEMPERATURE = 0x00
    REG_CONFIGURATION = 0x01
    REG_T_LOW = 0x02
    REG_T_HIGH = 0x03

    def __init__(self, bus: int = 1, address: int = 0x48,
                 extended_mode: bool = False):
        """Initialize TMP102 driver on the given I2C bus and address."""
        from smbus2 import SMBus

        self.address = address
        self.bus = SMBus(bus)
        self.extended_mode = extended_mode

        self._configure(extended_mode)

    def _configure(self, extended_mode: bool):
        """Configure TMP102 for continuous conversion."""
        config = self.bus.read_i2c_block_data(
            self.address, self.REG_CONFIGURATION, 2)

        # Ensure continuous mode (SD=0), keep default 4 Hz rate
        config[0] &= 0xFE  # Clear SD bit

        if extended_mode:
            config[1] |= 0x10   # Set EM bit
        else:
            config[1] &= 0xEF   # Clear EM bit

        self.bus.write_i2c_block_data(
            self.address, self.REG_CONFIGURATION, config)

    def read_temperature(self):
        """Read temperature in degrees Celsius from TMP102."""
        data = self.bus.read_i2c_block_data(
            self.address, self.REG_TEMPERATURE, 2)

        if self.extended_mode:
            raw = ((data[0] << 8) | data[1]) >> 3
            if raw > 4095:
                raw -= 8192
        else:
            raw = ((data[0] << 8) | data[1]) >> 4
            if raw > 2047:
                raw -= 4096

        return raw * 0.0625

    def close(self):
        """Release the I2C bus."""
        self.bus.close()
