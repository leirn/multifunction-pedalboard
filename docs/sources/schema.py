"""Schéma électrique complet du pédalier multifonction (schemdraw)."""
import schemdraw
import schemdraw.elements as elm

schemdraw.config(fontsize=10, unit=2.2, lw=1.1)
T = lambda d, xy, txt, size=13: d.add(elm.Label().at(xy).label(txt, fontsize=size, halign='left', valign='bottom'))

def net(d, at, direction, length, name, loc=None):
    """Fil terminé par un nom de net (liaison par étiquette)."""
    ln = getattr(elm.Line().at(at), direction)(length)
    side = {'left': 'left', 'right': 'right', 'up': 'top', 'down': 'bottom'}[direction]
    d.add(ln)
    d.add(elm.Dot(open=True).at(ln.end).label(name, loc=loc or side, fontsize=9))
    return ln

with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=10)

    # ===================== A. ESP32-S3 =====================
    T(d, (0, 2), "A. ESP32-S3-DevKitC-1 N16R8")
    left = [('3V3', 'p3v3'), ('5V', 'p5v'), ('GND', 'gnd'),
            ('GPIO4', 'g4'), ('GPIO5', 'g5'), ('GPIO6', 'g6'), ('GPIO7', 'g7'), ('GPIO8', 'g8'),
            ('GPIO15', 'g15'), ('GPIO16', 'g16'), ('GPIO17', 'g17'), ('GPIO18', 'g18'), ('GPIO9', 'g9')]
    right = [('GPIO10', 'g10'), ('GPIO11', 'g11'), ('GPIO12', 'g12'), ('GPIO13', 'g13'), ('GPIO14', 'g14'),
             ('GPIO40', 'g40'), ('GPIO1', 'g1'), ('GPIO2', 'g2'), ('GPIO41', 'g41'), ('GPIO42', 'g42'), ('USB (19/20)', 'usb')]
    pins = [elm.IcPin(name=n, side='left', anchorname=a) for n, a in reversed(left)] + \
           [elm.IcPin(name=n, side='right', anchorname=a) for n, a in reversed(right)]
    ic = d.add(elm.Ic(pins=pins, w=7, pinspacing=1.0, edgepadH=0.8).at((4, -15)).right())
    lnets = {'p3v3': '+3V3', 'p5v': '+5V (VBUS)', 'gnd': 'GND', 'g4': 'SW1', 'g5': 'SW2', 'g6': 'SW3', 'g7': 'SW4', 'g8': 'FN1',
             'g15': 'SW5', 'g16': 'SW6', 'g17': 'SW7', 'g18': 'SW8', 'g9': 'FN2'}
    rnets = {'g10': 'libre', 'g11': 'OLED_SDA (MOSI)', 'g12': 'OLED_SCL (SCK)', 'g13': 'OLED_DC', 'g14': 'OLED_RES',
             'g40': 'LED_DATA', 'g1': 'EXP1', 'g2': 'EXP2', 'g41': 'KAT_A', 'g42': 'KAT_B', 'usb': 'embase USB-C panneau'}
    for a, n in lnets.items():
        net(d, getattr(ic, a), 'left', 1.2, n)
    for a, n in rnets.items():
        net(d, getattr(ic, a), 'right', 1.2, n)
    d.add(elm.Label().at((0.5, -16.6)).label("Port « COM » : téléversement / alimentation de secours", fontsize=9, halign='left'))

    # ===================== B. Footswitches =====================
    x0, y0 = 22, 2
    T(d, (x0, y0), "B. Footswitches SPST momentanés : bloc SW1–SW8 + FN1, FN2")
    gp = ['GPIO4', 'GPIO5', 'GPIO6', 'GPIO7', 'GPIO8', 'GPIO15', 'GPIO16', 'GPIO17', 'GPIO18', 'GPIO9']
    nm = ['SW1', 'SW2', 'SW3', 'SW4', 'FN1', 'SW5', 'SW6', 'SW7', 'SW8', 'FN2']
    for i in range(10):
        x = x0 + 1 + (i % 5) * 3.0
        y = y0 - 1.5 - (i // 5) * 6.5
        d.add(elm.Dot(open=True).at((x, y)).label(nm[i], loc='top', fontsize=9))
        sw = d.add(elm.Button().at((x, y)).down(2.5).label(gp[i], loc='bottom', fontsize=8, ofst=0.25))
        d.add(elm.Ground().at(sw.end))
    d.add(elm.Label().at((x0, y0 - 14.3)).label("Pull-up interne (INPUT_PULLUP) : aucune résistance.\nFils > 40 cm : 100 nF entre SWn et GND si parasites.", fontsize=9, halign='left', valign='top'))

    # ===================== C. OLED =====================
    x0, y0 = 38, 2
    T(d, (x0, y0), "C. OLED 2,42\" SSD1309 (SPI)")
    opins = [('GND', 'gnd'), ('VCC', 'vcc'), ('SCL', 'scl'), ('SDA', 'sda'), ('RES', 'res'), ('DC', 'dc'), ('CS', 'cs')]
    ol = d.add(elm.Ic(pins=[elm.IcPin(name=n, side='left', anchorname=a) for n, a in reversed(opins)],
                      w=4.5, pinspacing=1.0, edgepadH=0.6).at((x0 + 9, y0 - 9)).right())
    d.add(elm.Label().at((ol.cs[0] + 1.6, ol.cs[1] - 1.8)).label('OLED 128×64', fontsize=10, halign='left'))
    onets = {'gnd': 'GND', 'vcc': '+3V3', 'scl': 'OLED_SCL (GPIO12)', 'sda': 'OLED_SDA (GPIO11)',
             'res': 'OLED_RES (GPIO14)', 'dc': 'OLED_DC (GPIO13)', 'cs': 'GND (pont sur le module)'}
    for a, n in onets.items():
        net(d, getattr(ol, a), 'left', 1.2, n)
    d.add(elm.Label().at((x0, y0 - 11)).label("Module en SPI d'usine (R4 en place).\nCS relié à GND : nappe 6 fils suffisante.", fontsize=9, halign='left', valign='top'))

    # ===================== D. LEDs WS2812 =====================
    x0, y0 = 0, -18
    T(d, (x0, y0), "D. LEDs WS2812D-F5 (×10, chaîne SW1 → SW8 → FN1 → FN2, refermée sur la plaque)")
    p5 = d.add(elm.Dot(open=True).at((x0 + 0.5, y0 - 2)).label('+5V (VBUS)', loc='left', fontsize=9))
    dio = d.add(elm.Schottky().at(p5.center).right(3).label('1N5817', loc='top', fontsize=9))
    vled = dio.end
    d.add(elm.Dot().at(vled).label('+VLED ≈ 4,6 V', loc='top', fontsize=9, ofst=0.6))
    cb = d.add(elm.Capacitor(polar=True).at(vled).down(2.5).label('470 µF\n10 V', loc='bottom', fontsize=9, ofst=0.2))
    d.add(elm.Ground().at(cb.end))
    rail = d.add(elm.Line().at(vled).right(3))
    dat = d.add(elm.Dot(open=True).at((x0 + 0.5, y0 - 7)).label('LED_DATA (GPIO40)', loc='left', fontsize=9))
    rr = d.add(elm.Resistor().at(dat.center).right(3).label('330 Ω', fontsize=9))
    prev_dout = rr.end
    xs = [x0 + 9, x0 + 15.5, None, x0 + 25]
    labels = ['SW1', 'SW2', None, 'FN2']
    for k, (xl, lab) in enumerate(zip(xs, labels)):
        if xl is None:
            d.add(elm.Label().at((x0 + 21.2, y0 - 7)).label('…  SW3 … SW8, FN1  …', fontsize=10))
            prev_dout = None
            continue
        led = d.add(elm.Ic(pins=[elm.IcPin(name='DIN', side='left', anchorname='din'),
                                 elm.IcPin(name='DOUT', side='right', anchorname='dout'),
                                 elm.IcPin(name='VDD', side='top', anchorname='vdd'),
                                 elm.IcPin(name='GND', side='bottom', anchorname='gnd')],
                           w=3.4, h=2.6, plblsize=8).at((xl, y0 - 8.4)).right())
        d.add(elm.Label().at((led.gnd[0] + 0.5, led.gnd[1] - 0.7)).label(lab, fontsize=9, halign='left'))
        if prev_dout is not None:
            d.add(elm.Wire('-|').at(prev_dout).to(led.din) if abs(prev_dout[1] - led.din[1]) < 0.01 else elm.Wire('|-').at(prev_dout).to(led.din))
        else:
            d.add(elm.Line().at(led.din).left(1.2))
        d.add(elm.Line().at(led.vdd).toy(y0 - 2))
        d.add(elm.Dot().at((led.vdd[0], y0 - 2)))
        g = d.add(elm.Line().at(led.gnd).down(0.6))
        d.add(elm.Ground().at(g.end))
        cap = d.add(elm.Capacitor().at((led.vdd[0] + 1.6, y0 - 2)).down(2.2).label('100 nF', loc='bottom', fontsize=8))
        d.add(elm.Dot().at((led.vdd[0] + 1.6, y0 - 2)))
        d.add(elm.Ground().at(cap.end))
        prev_dout = led.dout
        if lab == 'LED2':
            d.add(elm.Line().at(led.dout).right(1.2))
    d.add(elm.Line().at(vled).tox(x0 + 25 + 1.3 + 1.6))

    # ===================== E. Pédales d'expression =====================
    x0, y0 = 30, -18
    T(d, (x0 + 2, y0), "E. Pédales d'expression (×2)")
    jk = d.add(elm.AudioJack(ring=True).at((x0 + 4, y0 - 5)).label('EXP1\njack 6,35 TRS', loc='left', fontsize=9))
    t = d.add(elm.Line().at(jk.tip).right(1))
    r1 = d.add(elm.Resistor().at(t.end).right(2.5).label('1 kΩ', fontsize=9))
    node = r1.end
    d.add(elm.Dot().at(node))
    out = d.add(elm.Line().at(node).right(3.2))
    d.add(elm.Dot(open=True).at(out.end).label('EXP1 (GPIO1)', loc='right', fontsize=9))
    c1 = d.add(elm.Capacitor().at(node).down(2.4).label('100 nF', loc='bottom', fontsize=8))
    d.add(elm.Ground().at(c1.end))
    l2 = d.add(elm.Line().at(node).right(1.6))
    d.add(elm.Dot().at(l2.end))
    r2 = d.add(elm.Resistor().at(l2.end).down(2.4).label('100 kΩ', loc='bottom', fontsize=8))
    d.add(elm.Ground().at(r2.end))
    net(d, jk.ring, 'right', 1.0, '+3V3')
    sl = d.add(elm.Line().at(jk.sleeve).right(0.5))
    d.add(elm.Line().at(sl.end).down(1.2))
    d.add(elm.Ground())
    d.add(elm.Label().at((x0 + 1, y0 - 11.5)).label("Tip = curseur, Ring = +3V3, Sleeve = GND (convention Boss/Roland).\nEXP2 identique sur GPIO2. Jamais de 5 V sur ces prises.",
                                                   fontsize=9, halign='left', valign='top'))

    # ===================== F. Katana FOOT CONTROL =====================
    x0, y0 = 0, -33
    T(d, (x0, y0), "F. Katana FOOT CONTROL (émulation FS-6/FS-7, mode FS-5L)")
    jy = y0 - 6
    for k, (gpio, netname, contact) in enumerate([('GPIO41', 'KAT_A', 'tip'), ('GPIO42', 'KAT_B', 'ring')]):
        yy = y0 - 3 - k * 6
        g = d.add(elm.Dot(open=True).at((x0 + 0.5, yy)).label(f'{netname} ({gpio})', loc='left', fontsize=9))
        r = d.add(elm.Resistor().at(g.center).right(3).label('1 kΩ', fontsize=9))
        op = d.add(elm.Optocoupler(anchor='anode').at(r.end).right().label(f'PC817 #{k+1}', loc='top', fontsize=9))
        d.add(elm.Ground().at(op.cathode))
        lc = d.add(elm.Line().at(op.collector).right(2.5 + k * 1.2))
        d.add(elm.Label().at(lc.end).label('Tip' if contact == 'tip' else 'Ring', loc='right', fontsize=9))
        le = d.add(elm.Line().at(op.emitter).right(1))
        d.add(elm.Label().at(le.end).label('Sleeve', loc='right', fontsize=9))
    kj = d.add(elm.AudioJack(ring=True).at((x0 + 17.5, y0 - 5)).right().label('KATANA\njack 6,35 TRS', loc='left', fontsize=9))
    for anc, nm in (('tip', 'Tip'), ('ring', 'Ring'), ('sleeve', 'Sleeve')):
        net(d, getattr(kj, anc), 'right', 1.2, nm)
    d.add(elm.Label().at((x0 + 17, y0 - 9)).label("« Tip », « Ring », « Sleeve » : reliés par nom aux optocoupleurs.\n" + "\nTip = BANK A/B, Ring = CH1/CH2,\nSleeve commun.\nCâble stéréo vers FOOT CONTROL.\nIsolation galvanique : pas de masse commune.",
                                                  fontsize=9, halign='left', valign='top'))

    # ===================== G. Alimentation =====================
    x0, y0 = 38, -33
    T(d, (x0, y0), "G. Alimentation et USB")
    d.add(elm.Label().at((x0, y0 - 1.2)).label(
        "• USB-C panneau → port « USB » de la carte (natif, GPIO19/20) :\n   USB MIDI vers le PC, et +5 V (VBUS) pour tout le pédalier.\n"
        "• +3V3 : régulateur de la carte → OLED, pédales d'expression.\n"
        "• +5V (VBUS) → 1N5817 → LEDs (≈ 4,6 V, signal 3,3 V reconnu).\n"
        "• Consommation : ≈ 150 mA typique, < 450 mA LEDs à fond.\n"
        "• Toutes les masses (GND) sont communes, sauf côté Katana\n   (isolé par les optocoupleurs).\n"
        "• Libres : GPIO 10, 21, 39, 47.\n• Liaisons : 1 nappe 6 fils par switch + LED\n   (SW, GND, +VLED, GND, DIN, DOUT), 1 pour l'OLED.",
        fontsize=9, halign='left', valign='top'))

    d.save('./schema-electrique.svg')
    d.save('./schema-electrique.png', dpi=110)
    d.save('./schema-electrique.pdf')
print("ok")
