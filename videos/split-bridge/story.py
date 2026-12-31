"""She Cut Her New Bridge in Half - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 18, -11.5
TAIL = 1.3
S = lambda say, *sfx: dict(say=say, sfx=[(n + '.wav', a, v) for n, a, v in sfx])     # own sounds: make_sounds.py
SHOTS = [
    S('She built a brand new bridge.', ('pop', 0., .34), ('rev', .0, .2), ('rev', 'new', .16)),
    S('Then she sawed', ('grind', 0., .34)),
    S('it in half.', ('crack', 'half', .5), ('stretch', 'half+.12', .16)),
    S('Her boss nearly fainted.', ('water', 0., .12), ('birds', 'nearly', .13), ('fall', 'fainted', .2)),
    S('"I paid for one bridge, not two!"'),
    S('So that night,'),
    S('he sneaked back,'),
    S('and filled the gap with cement.'),
    S('Smooth. Perfect.'),
    S('He was so proud,'),
    S('he signed it.'),
    S('Then came the hottest day of summer.'),
    S('And the bridge started to grow.'),
    S('But now it had nowhere to go.'),
    S('Boom!'),
    S('The road popped up like a tent.'),
    S('By lunchtime, someone was camping in it.'),
    S('You see, bridges stretch when they get hot.'),
    S('That little gap gives them room.'),
    S("It's called an expansion joint."),
    S("It's the bump bump you feel when you drive across."),
    S('So who filled it in?'),
    S('The boss had no idea.'),
    S('"Must\'ve been vandals," he said.'),
    S('Then she pointed'),
    S('at the signature.'),
]
