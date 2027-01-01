"""Why Did He Leave the Middle of His Forest Empty? - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 16, -12
TAIL = 1.0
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
    S('His family knew the reason.', ('robin', .1, .12), ('hmm', 'reason', .16)),
    S('But they kept it a secret.', ('shh', 'secret-.05', .3)),
    S('Every spring, daffodils came up in there.', ('bloom', .15, .34), ('robin', 'up', .14)),
    S('And sometimes, he just went in', ('grasssteps', .05, .3)),
    S('and sat down.', ('creak', 'down', .26)),
    S('Alone.', ('wind', 0., .3)),
    S('It stayed hidden for years.', ('seasons', 0., .26), ('wind', 0., .16)),
    S('Then, in 2012,', ('ding1', '2012', .2), ('burner', .1, .2)),
    S('a man floated over the farm', ('wind', 0., .2), ('robin', .5, .12)),
    S('in a hot air balloon.', ('burner', .1, .36)),
    S('He looked down.', ('gasp', 'down+.1', .26)),
    S('And he grabbed his camera.', ('grab', 'grabbed', .3), ('shutter', 'camera+.3', .5)),
    S('The empty space was a heart.', ('awe', 0., .4), ('beat', 'heart', .5)),
    S("The farmer's name was Winston.", ('robin', .3, .1)),
    S('In 1995, he lost his wife, Janet.', ('bell1', 'lost', .2)),
    S("They'd been married for thirty three years.", ('harp', 0., .2), ('bell1', 'thirty', .14)),
    S('So he planted her a forest.', ('dig', .2, .3), ('wave', 'forest-.1', .34)),
    S('But look closer.', ('swish', 0., .24)),
    S('Look at the tip of the heart.', ('swish', 0., .2), ('shine', 'tip', .24)),
    S("It's pointing at something.", ('fly', 0., .3)),
    S('The place where Janet grew up.', ('shine', 0., .24), ('giggle', 'grew', .14)),
    S('So the middle was never empty.', ('bell1', 'never', .2), ('wind', 0., .14)),
    S('It was hers.', ('awe', 0., .36), ('beat', 'hers', .45)),
]
