"""What If Carrying SOUP Made You the Best Driver in the World? - part 1, the opening; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # voice_part_1.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 19, -12.5
TAIL = 1.1
S = lambda say, *sfx: dict(say=say, sfx=[(n + '.wav', a, v) for n, a, v in sfx])     # own sounds: make_sounds.py
SHOTS = [
    S('What if carrying soup', ('racer', 0., .34), ('slosh', 'soup', .22)),
    S('made you the best driver', ('racer2', 0., .3), ('zoom', .35, .3), ('zoom', .95, .26)),
    S('in the world,', ('cheer', 0., .32), ('tada', 'world', .22)),
    S('and you had no idea?', ('cheer', 0., .1), ('huh', 'idea', .24), ('click', 'no', .3)),
    S('You are one day old.', ('musicbox', 0., .22), ('coo', 'old+.1', .2)),
    S('Everyone brings flowers.', ('rustle', .05, .22), ('rustle', .5, .2), ('sneeze', 'flowers+.42', .26)),
    S('Grandpa brings a steering wheel.', ('door', 0., .5), ('honkw', 'wheel+.1', .26)),
    S('He puts it in your tiny hands', ('grab', 'hands', .3)),
    S('and slowly turns the hospital bed.', ('castor', .1, .26)),
    S('You turn the wheel the right way.', ('castor', 0., .2), ('screech', 'wheel', .22)),
    S('Grandpa looks at his stopwatch.', ('click', 'stopwatch', .36), ('ticks', 0., .16)),
    S('"Point two seconds," he whispers.', ('ding1', 0., .24)),
    S('"Good baby."', ('coo', .5, .2), ('pat', .15, .24)),
    S("Your mother asks what he's doing.", ('squeakb', 0., .2)),
    S('"Nothing," says Grandpa.', ('whistleg', .3, .14), ('castor', .45, .26)),
    S('"Just a toy."', ('screech', .1, .28), ('racer2', .1, .14)),
    S('You are four.', ('boink', 0., .26), ('cluck', .5, .14)),
    S('Grandpa has a job for you.', ('boots', 0., .2)),
    S('A wheelbarrow,', ('rattle', 0., .3)),
    S('a bumpy path,', ('boink', .1, .2), ('boink', .35, .2), ('boink', .6, .2)),
    S('and one bowl of soup,', ('bowlset', 'bowl', .34)),
    S('filled right to the top.', ('pourdrip', 0., .26), ('drip', 'top+.15', .4)),
    S('"Take it to Grandma," he says.', ('pat', .1, .2)),
    S('"Don\'t spill a drop."', ('dun', 0., .26)),
    S('You spill everything.', ('rattle', 0., .3), ('thump', 'spill', .55), ('splat', 'everything+.3', .5)),
    S('The chickens are delighted.', ('cluck', 0., .3), ('cluck', .7, .26), ('slurp', 'delighted', .3)),
]
