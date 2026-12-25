from kb import MacroPad
from kmk.keys import KC
from kmk.extensions.media_keys import MediaKeys
from kmk.modules.encoder import EncoderHandler


keyboard = MacroPad()

# Add media keys extension for volume and media controls
keyboard.extensions.append(MediaKeys())

# Set up the rotary encoder module
encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)


encoder_handler.pins = (
    (keyboard.encoder_a, keyboard.encoder_b, keyboard.encoder_button),  # (Pin A, Pin B, Button Pin)
)

# Map encoder rotation to volume and the encoder button to mute
encoder_handler.map = [
    ((KC.VOLD, KC.VOLU, KC.MUTE),),  # (Counter-clockwise, Clockwise, Press)
]


keyboard.keymap = [
    [
        # Button 1 (SW1 - D10): Copy
        KC.LGUI(KC.C),
        
        # Button 2 (SW2 - D9): Paste
        KC.LGUI(KC.V),
        
        # Button 3 (SW3 - D8): Undo
        KC.LGUI(KC.Z),
        
        # Button 4 (SW4 - D7): Play/Pause media
        KC.MEDIA_PLAY_PAUSE,
        
        # Button 5 (SW5 - D6): Mute/Unmute audio
        KC.MUTE,
    ]
]


if __name__ == '__main__':
    keyboard.go()
