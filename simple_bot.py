"""
Colony X - First Principles Trading Bot
========================================
M15 Break-Of-Structure -> M1 Break-And-Retest -> M1 dynamic 0,8pip entry above/below candle M1 Break-And-Retest 

Elon Musk 5-Step Engineering Algorithm:

1. Question requirements - make requruirements less dumnb

2. Delete the part/process - remove first, DO NOT ADD !

3.Simplify/Optimize - make simpler then

4.Accelerate cycle time - make faster

5. Automate - automate the process last



Docstring for simple_bot
"""

PIP = 0.0001

def bos_m15(high, lows):
    """
        M15 Break-Of-Structure detection
    
    Indeksit: 
            [-1] = viimeisin high/low (newest)
            [-20:-1] = 19 previous highs/lows (reference point)
    Returns:
        1 = Bullish BOS, -1 = Bearish BOS, 0 = No BOS
    """ 
    return 1 if h

