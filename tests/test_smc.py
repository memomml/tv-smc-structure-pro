from smc_analyzer import detect_structure_breaks


def test_detects_bos_and_choch():
    highs =  [10, 11, 12, 11, 10, 11, 13, 14, 13, 12, 11, 10, 9,  8]
    lows =   [9,  10, 11, 10, 9,  10, 12, 13, 12, 11, 10, 9,  8,  7]
    closes = [9.5,10.5,11.5,10.5,9.5,10.5,12.5,13.5,12.5,11.5,10.5,9.5,8.5,7.5]
    events = detect_structure_breaks(highs, lows, closes, swing_len=2)
    kinds = [(e.kind, e.direction) for e in events]
    assert ("BoS", "BULL") in kinds
    assert ("CHoCH", "BEAR") in kinds
