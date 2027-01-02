"""Why Did She Build a Road to Nowhere? - words and sounds; pictures are in film3d/src (so far: the opening)"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 18, -12
TAIL = .5
S = lambda say, *sfx: dict(say=say, sfx=[(n + '.wav', a, v) for n, a, v in sfx])     # own sounds: make_sounds.py
SHOTS = [
    S('She built a road that goes', ('zoomin', 0., .34), ('beeps', .1, .1)),
    S('nowhere.', ('fallw', .05, .34), ('pebble', .45, .2)),
    S('Then she filled it with gravel.', ('gravel', 0., .5)),
    S('Her boss was furious.', ('crunch', 0., .3), ('kettle2', .25, .2)),
    S('"You forgot to finish it!"', ('grr', 0., .2), ('crunch', .7, .26)),
    S('But then, he had an idea.', ('hmm2', .1, .16), ('dingding', 'idea', .3)),
    S('Deep gravel.', ('dive', 0., .44)),
    S('Mountain view.', ('click2', .1, .24), ('eagle', .2, .14)),
    S('No traffic.', ('wind2', 0., .3), ('roll', .1, .2)),
    S('So he turned it into his private beach.', ('popA', .1, .3), ('popB', .42, .3), ('popA', .74, .3), ('popB', 1.0, .3), ('gull', 'beach', .2)),
    S('Umbrella.', ('whump', .05, .44)),
    S('Deck chair.', ('creak2', .1, .3), ('ahh', .3, .2)),
    S('Tiny little drink.', ('clinkg', 0., .26), ('sip', 'drink', .3)),
    S('"Best road you ever built," he said.', ('gull', .2, .18), ('surf', 0., .2)),
    S('Then, he heard a horn.', ('bighorn', 'horn-.1', .6)),
]
