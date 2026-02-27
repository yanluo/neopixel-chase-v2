strip = neopixel.create(DigitalPin.P0, 8, NeoPixelMode.RGB)
strip.set_brightness(240)
strip.show_color(neopixel.colors(NeoPixelColors.GREEN))
strip.show()

def on_forever():
    offset = 0
    while offset <= len(strip)():
        strip.set_pixel_color(offset, neopixel.colors(NeoPixelColors.RED))
        strip.show()
        basic.pause(500)
        strip.set_pixel_color(offset, neopixel.colors(NeoPixelColors.GREEN))
        strip.show()
        offset += 1
basic.forever(on_forever)
