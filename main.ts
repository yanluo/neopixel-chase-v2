let strip = neopixel.create(DigitalPin.P0, 8, NeoPixelMode.RGB)
strip.setBrightness(240)
strip.showColor(neopixel.colors(NeoPixelColors.Green))
strip.show()
basic.forever(function () {
    for (let offset = 0; offset <= strip.length(); offset++) {
        strip.setPixelColor(offset, neopixel.colors(NeoPixelColors.Red))
        strip.show()
        basic.pause(500)
        strip.setPixelColor(offset, neopixel.colors(NeoPixelColors.Green))
        strip.show()
    }
})
