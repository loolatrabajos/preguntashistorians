def on_button_pressed_ab():
    global Boton_A
    Boton_A += 1
    basic.show_number(Boton_A)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

Boton_A = 0
Boton_A = 0
basic.show_number(Boton_A)

def on_forever():
    if Boton_A == 2:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
basic.forever(on_forever)

def on_forever2():
    if Boton_A == 1:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever2)

def on_forever3():
    if Boton_A == 3:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever3)

def on_forever4():
    if Boton_A == 11:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever4)

def on_forever5():
    if Boton_A == 13:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever5)

def on_forever6():
    if Boton_A == 4:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever6)

def on_forever7():
    if Boton_A == 10:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever7)

def on_forever8():
    if Boton_A == 9:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever8)

def on_forever9():
    if Boton_A == 12:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever9)

def on_forever10():
    if Boton_A == 14:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever10)

def on_forever11():
    if Boton_A == 8:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever11)

def on_forever12():
    if Boton_A == 15:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever12)

def on_forever13():
    if Boton_A == 6:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever13)

def on_forever14():
    if Boton_A == 7:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever14)

def on_forever15():
    if Boton_A == 5:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
basic.forever(on_forever15)

def on_forever16():
    if Boton_A == 16:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever16)

def on_forever17():
    if Boton_A == 17:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever17)

def on_forever18():
    if Boton_A == 19:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever18)

def on_forever19():
    if Boton_A == 18:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever19)

def on_forever20():
    if Boton_A == 20:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever20)

def on_forever21():
    if Boton_A == 21:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever21)

def on_forever22():
    if Boton_A == 22:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever22)

def on_forever23():
    if Boton_A == 24:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever23)

def on_forever24():
    if Boton_A == 23:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever24)

def on_forever25():
    if Boton_A == 25:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever25)

def on_forever26():
    if Boton_A == 26:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever26)

def on_forever27():
    if Boton_A == 27:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever27)

def on_forever28():
    if Boton_A == 28:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever28)

def on_forever29():
    if Boton_A == 29:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever29)

def on_forever30():
    if Boton_A == 30:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever30)

def on_forever31():
    if Boton_A == 31:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever31)

def on_forever32():
    if Boton_A == 32:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever32)

def on_forever33():
    if Boton_A == 33:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever33)

def on_forever34():
    if Boton_A == 34:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever34)

def on_forever35():
    if Boton_A == 35:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever35)

def on_forever36():
    if Boton_A == 36:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever36)

def on_forever37():
    if Boton_A == 37:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever37)

def on_forever38():
    if Boton_A == 38:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever38)

def on_forever39():
    if Boton_A == 40:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever39)

def on_forever40():
    if Boton_A == 39:
        if input.button_is_pressed(Button.A):
            pins.digital_write_pin(DigitalPin.P1, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P1, 0)
        if input.button_is_pressed(Button.B):
            pins.digital_write_pin(DigitalPin.P0, 1)
            basic.pause(500)
            pins.digital_write_pin(DigitalPin.P0, 0)
basic.forever(on_forever40)
