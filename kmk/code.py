print("Starting")

import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation

keyboard = KMKKeyboard()

keyboard.row_pins = (board.GP7, board.GP8)
keyboard.col_pins = (board.GP2, board.GP3, board.GP4 )
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.keymap = [
    	[KC.A, KC.J, KC.I,
    	KC.B, KC.P, KC.L]
]

if __name__ == '__main__':
    keyboard.go()
