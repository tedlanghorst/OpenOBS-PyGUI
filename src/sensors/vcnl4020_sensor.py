from .vcnl4010_sensor import VCNL4010Sensor
import tkinter as tk
from tkinter import ttk


class VCNL4020Sensor(VCNL4010Sensor):
    """VCNL4020 sensor head. Measures like the VCNL4010 and adds an RGB status LED."""

    def __init__(self, parent_frame):
        super().__init__(parent_frame, name="VCNL4020")

    def configure_gui(self, parent_frame):
        """Add the VCNL4010 controls, then the status LED option."""
        super().configure_gui(parent_frame)

        self.cb_status_led_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            self.setting_frame,
            text="Status LED",
            variable=self.cb_status_led_var,
        ).grid(row=1, column=0, columnspan=2, sticky="w")

    def get_settings_words(self):
        """Settings words for VCNL4020: measurement flags, LED current (mA), status LED on/off."""
        words = super().get_settings_words()
        words.append("1" if self.cb_status_led_var.get() else "0")
        return words
