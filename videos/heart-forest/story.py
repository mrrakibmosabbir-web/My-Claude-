"""Why Did He Leave the Middle of His Forest Empty? - words and sounds; pictures are in film3d/src (so far: the opening)"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 16, -12
TAIL = .5
S = lambda say, *sfx: dict(say=say, sfx=[(n + '.wav', a, v) for n, a, v in sfx])     # own sounds: make_sounds.py
SHOTS = [
    S('Why would a farmer plant', ('dig', 0., .4), ('dig', .5, .34), ('leafpop', 'plant', .34), ('wind', 0., .1)),
    S('six thousand trees,', ('wave', 0., .36), ('harp', .1, .16)),
    S('and leave the middle empty?', ('wind', 0., .3), ('robin', 'empty+.1', .18)),
    S('No house.', ('thud', .1, .4), ('poof', .62, .36)),
    S('No barn.', ('thud', .1, .4), ('poof', .56, .36)),
    S('Not even a scarecrow.', ('thud', .1, .26), ('poof', .94, .36)),
    S('From the road,', ('carpass', 0., .3)),
    S("you'd never notice.", ('carpass', 0., .22), ('hum', .2, .16)),
    S('It just looked like trees.', ('robin', 0., .16), ('baa', 'trees+.05', .3)),
]
