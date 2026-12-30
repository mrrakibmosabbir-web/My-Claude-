"""Why Wide Roads Don't Work - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 18, -11.5
TAIL = 1.2
S = lambda say, *sfx: dict(say=say, sfx=list(sfx))
SHOTS = [
    S('The boss built a road so wide,', ('whoosh', 0., .2), ('ding', 'wide', .12)),
    S('a plane landed on it.', ('rumble', 0., .35), ('squeak', 'landed', .15), ('boom', 'landed', .25)),
    S('Hers was so narrow,', ('whoosh', 0., .2), ('boing', 'narrow', .18)),
    S('two cars had to hold their breath.', ('rumble', 0., .2), ('pop', 'hold', .2), ('squeak', 'breath', .12)),
    S('"Did you run out of road?"', ('pop', 0., .15), ('boing', 'road', .12)),
    S('Everyone called it the Skinny Road.', ('whoosh', 0., .2), ('boing', 'skinny', .2)),
    S('But on his, drivers had tons of room.', ('whoosh', 0., .25), ('rumble', 0., .2)),
    S('So they relaxed.', ('sparkle', 'relaxed', .12)),
    S('And went faster. And faster.', ('whoosh', 0., .25), ('whoosh', 1., .35), ('riser', 0., .12)),
    S('One pizza guy arrived before anyone ordered.', ('whoosh', 0., .25), ('thud', 'arrived', .3), ('ding', 'ordered', .12)),
    S("But he couldn't stop.", ('squeak', 0., .15), ('rumble', 0., .25)),
    S('He flew past the house,', ('whoosh', 'flew', .4), ('pop', 'house', .2)),
    S('through a car wash,', ('flutter', 0., .25), ('whoosh', 'wash', .3)),
    S('and came out sparkling clean.', ('whoosh', 0., .25), ('sparkle', 'sparkling', .2)),
    S('You see, wide lanes feel safe.', ('whoosh', 0., .15), ('pop', 'wide', .2)),
    S('And when you feel safe,', ('pop', 0., .12)),
    S('you speed up without noticing.', ('riser', 0., .15), ('tick', 'without', .25)),
    S('So on many city streets,', ('whoosh', 0., .2), ('bell', 'city', .08)),
    S('narrow lanes quietly slow you down.', ('whoosh', 'narrow', .2), ('boing', 'slow', .12)),
    S('No police. No signs.', ('pop', 'police', .25), ('pop', 'signs', .25)),
    S('Just less space.', ('squeak', 'less', .1), ('ding', 'space', .12)),
    S('Next morning, the boss tried to cross his own road.', ('bell', 0., .1), ('steps', 'tried', .2)),
    S('He packed a tent.', ('whoosh', 0., .2), ('twang', 'tent', .25), ('fire', 'tent', .1)),
]
