"""Why Straight Highways Don't Work - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC = 'country.wav'
TAIL = 1.0
S = lambda say, *sfx: dict(say=say, sfx=list(sfx))
SHOTS = [
    S('She was paid to build a straight road.', ('coins', 'paid', .25), ('pop', 'straight', .15)),
    S('She built it crooked.', ('whoosh', 0., .2), ('rumble', 0., .25), ('boing', 'crooked', .2)),
    S('Her boss grabbed the map.', ('whoosh', 'grabbed', .25), ('flutter', 'grabbed+.1', .25)),
    S('"Did you sneeze while drawing this?"', ('pop', 0., .15), ('squeak', 'sneeze', .1)),
    S('Drivers called it the Drunk Snake.', ('whoosh', 0., .2), ('boing', 'drunk', .2), ('rumble', 0., .2)),
    S('So the boss built his own road next door.', ('rumble', 0., .35), ('whoosh', 'own', .15)),
    S('Perfectly straight.', ('whoosh', 0., .15), ('ding', 'straight', .15)),
    S('Perfectly smooth.', ('sparkle', 'smooth', .15)),
    S('Everyone chose his.', ('rumble', 0., .3), ('whoosh', 0., .15), ('whoosh', 'chose', .15)),
    S('No turns. No surprises.', ('rumble', 0., .25)),
    S('Nothing to do.', ('tick', 'nothing', .3), ('tick', 'to', .3), ('tick', 'do', .3)),
    S('Ten minutes later, one truck driver stopped blinking.', ('whoosh', 0., .2), ('rumble', 0., .15), ('tick', 'stopped', .3), ('ding', 'blinking', .1)),
    S('His eyes were open,', ('pop', 'eyes', .2)),
    S('but his brain had gone home.', ('pop', 'brain', .25), ('steps', 'brain+.1', .25), ('squeak', 'gone', .08)),
    S('Slowly, his truck drifted off the road,', ('rumble', 0., .35), ('riser', 'off', .12)),
    S('and smashed through a giant sign.', ('boom', 'smashed', .5), ('thud', 'smashed', .4), ('flutter', 'smashed+.1', .3), ('chips', 'smashed+.3', .3)),
    S('The driver was fine.', ('pop', 'driver', .2), ('ding', 'fine', .15)),
    S('The sign said, "World\'s Safest Road."', ('whoosh', 0., .15), ('thud', 'safest', .25), ('squeak', 'road', .08)),
    S('You see, when nothing changes,', ('whoosh', 0., .2), ('tick', 'nothing', .3), ('tick', 'changes', .3)),
    S('your brain stops paying attention.', ('pop', 'brain', .15), ('thud', 'attention', .2)),
    S("It's called highway hypnosis.", ('whoosh', 0., .2), ('riser', 'highway', .12)),
    S('A gentle curve gives your hands a job,', ('whoosh', 0., .2), ('sparkle', 'curve', .12), ('squeak', 'hands', .07)),
    S('and wakes your brain up.', ('alarm', 'wakes', .1), ('pop', 'up', .25)),
    S('Next morning, the boss drove to work.', ('bell', 0., .12), ('rumble', 'drove', .25)),
    S('He took the Drunk Snake.', ('whoosh', 0., .2), ('boing', 'snake', .22), ('sparkle', 'snake+.2', .1)),
]
