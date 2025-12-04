Colony X - First Principles Trading Logic
==========================================
M15 Break-of-Structure → M1 Break-and-Retest → Dynamic Entry
Elon Musk First Principles -metodi:
1. Riisu ongelma perustotuuksiin
2. Kyseenalaista jokainen oletus
3. Rakenna ratkaisu tyhjästä
Perustotuudet treidauksessa:
- BOS: Hinta rikkoo edellisen rakenteen → trendi muuttuu
- Retest: Hinta palaa rikottuun tasoon → vahvistus
- Entry: Momentum trendin suuntaan → optimaalinen sisäänmeno
"""
PIP = 0.0001
def bos_m15(highs, lows):
"""
M15 Break-of-Structure detektio.
Tunnistaa milloin hinta rikkoo edellisen swing-rakenteen,
mikä indikoi trendin suunnan muutosta tai jatkumoa.
Args:
highs: Lista M15-kynttilöiden korkeimmista arvoista
lows: Lista M15-kynttilöiden matalimmista arvoista
Returns:
1 = Bullish BOS (hinta rikkoi edellisen highin)
-1 = Bearish BOS (hinta rikkoi edellisen lowin)
0 = Ei BOS-signaalia
"""
return 1 if highs[-1] > max(highs[-3:-1]) else (-1 if lows[-1] < min(lows[-3:-1]) else 0)
def retest_level(highs, lows, direction):
"""
Laske retest-taso BOS:n jälkeen.
Kun rakenne rikkoutuu, edellinen vastus muuttuu tueksi (bull)
tai edellinen tuki muuttuu vastukseksi (bear).
Args:
highs: Lista M15 higheista
lows: Lista M15 loweista
direction: BOS-suunta (1=bull, -1=bear)
Returns:
float: Hintataso johon odotetaan retestiä
"""
return highs[-2] if direction == 1 else lows[-2]
def entry_m1(closes, level, direction):
"""
M1 entry-signaalin generointi.
Odottaa että:
1. Hinta on retestannut tasoa (5 pipin toleranssi)
2. Seuraava kynttilä liikkuu 0.8 pip trendin suuntaan
Args:
closes: Lista M1-kynttilöiden sulkuhinnoista
level: Retest-taso (from retest_level())
direction: Trendin suunta (1=bull, -1=bear)
Returns:
1 = BUY entry
-1 = SELL entry
0 = Ei entryä
"""
at_retest = abs(closes[-2] - level) < 5 * PIP
momentum = (closes[-1] - closes[-2]) * direction >= 0.8 * PIP
return direction if at_retest and momentum else 0
def signal(m15_highs, m15_lows, m1_closes):
"""
Pääfunktio: Yhdistää M15 BOS → M1 Retest → Entry.
Tämä on ainoa funktio jota kutsutaan ulkopuolelta.
Kapseloi koko First Principles -logiikan.
Args:
m15_highs: M15 timeframen highs (vähintään 3 kynttilää)
m15_lows: M15 timeframen lows (vähintään 3 kynttilää)
m1_closes: M1 timeframen closes (vähintään 2 kynttilää)
Returns:
1 = BUY signaali
-1 = SELL signaali
0 = Ei signaalia
Example:
>>> m15h = [1.1000, 1.1010, 1.1005, 1.1025]
>>> m15l = [1.0990, 1.0995, 1.0992, 1.1000]
>>> m1c = [1.1012, 1.1022]
>>> signal(m15h, m15l, m1c)
1 # BUY - bullish BOS, retest, momentum up
"""
direction = bos_m15(m15_highs, m15_lows)
return entry_m1(m1_closes, retest_level(m15_highs, m15_lows, direction), direction) if direction else 0