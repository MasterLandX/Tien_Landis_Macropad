import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners.keypad import KeysScanner

# Define the keyboard hardware configuration (Seeed XIAO RP2040)
class MacroPad(KMKKeyboard):
    def __init__(self):
        # Initialize the parent class
        super().__init__()

        # Each switch connects its own GPIO directly to GND (no diodes, no matrix),
        # so a pressed key reads low. The order here is the keymap order.
        self.matrix = KeysScanner(
            pins=(
                board.D10,  # SW1 - GPIO3
                board.D9,   # SW2 - GPIO4
                board.D8,   # SW3 - GPIO2
                board.D7,   # SW4 - GPIO1
                board.D6,   # SW5 - GPIO0
            ),
            value_when_pressed=False,
        )

        # Rotary encoder pins (SW6)
        self.encoder_a = board.D2       # GPIO28
        self.encoder_b = board.D1       # GPIO27
        self.encoder_button = board.D0  # GPIO26

        # RGB LED data pin for SK6812MINI LEDs
        self.rgb_pin = board.D4  # GPIO6
        self.num_pixels = 2  # D1 and D2 on your board
