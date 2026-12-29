"""Why Flat Roads Don't Work - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC = 'tune.wav'
TAIL = 1.1
S = lambda say, *sfx: dict(say=say, sfx=list(sfx))
RAIN = ('hiss', 0., .1)
SHOTS = [
    S('The boss built the flattest road on Earth.', ('rumble', 0., .3), ('ding', 'flattest', .15)),
    S('Hers had a hump in the middle.', ('whoosh', 0., .2), ('boing', 'hump', .25)),
    S('"Did you build it over a camel?"', ('pop', 0., .15), ('squeak', 'camel', .12)),
    S('Everyone called it the Camel Road.', ('whoosh', 0., .2), ('boing', 'camel', .2), ('rumble', 0., .2)),
    S("But his was so flat, a marble wouldn't roll.", ('whoosh', 0., .15), ('ding', 'marble', .15), ('tick', 'roll', .3)),
    S('Then it rained.', ('pop', 0., .2), ('boom', 'rained', .35)),
    S('On the flat road, the water had nowhere to go.', ('whoosh', 0., .15), ('riser', 'water', .1)),
    S('So it stayed.', ('pop', 'stayed', .25), ('squeak', 'stayed+.1', .08)),
    S('One driver hit the brakes.', ('whoosh', 0., .2), ('thud', 'hit', .5), ('squeak', 'brakes', .15)),
    S('Nothing happened.', ('tick', 'nothing', .3), ('tick', 'happened', .3)),
    S("His tires weren't touching the road anymore.", ('whoosh', 0., .2), ('pop', 'touching', .2)),
    S('He was surfing.', ('whoosh', 0., .3), ('twang', 'surfing', .3)),
    S('He slid right past the boss,', ('whoosh', 'slid', .35), ('rumble', 0., .2)),
    S('and waved.', ('pop', 'waved', .2), ('whoosh', 'waved', .3)),
    S('You see, a thin layer of water', ('whoosh', 0., .2), ('sparkle', 'thin', .12)),
    S('can lift your tires off the road.', ('riser', 0., .12), ('pop', 'lift', .25)),
    S("It's called hydroplaning.", ('whoosh', 0., .3)),
    S('So many roads are secretly higher in the middle.', ('whoosh', 0., .2), ('boing', 'higher', .2), ('sparkle', 'secretly', .1)),
    S('You barely notice it,', ('rumble', 0., .25)),
    S('but the rain does.', ('pop', 'rain', .25), ('squeak', 'does', .1)),
    S('It runs right off the sides.', ('whoosh', 'runs', .3), ('sparkle', 'sides', .12)),
    S('Next morning,', ('bell', 0., .12)),
    S('the boss got to work on time.', ('ding', 'time', .2), ('tick', 'work', .2)),
    S('He came by boat.', ('whoosh', 0., .25), ('twang', 'boat', .25), ('squeak', 'boat+.4', .1)),
]
