"""Why Can't a Tank Crush This Czech Trap? - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # own_voice.wav is used
MUSIC = 'march.wav'
TAIL = 1.0
S = lambda say, *sfx: dict(say=say, sfx=list(sfx))
SHOTS = [
    S('Three steel beams can stop', ('whoosh', 0., .2), ('thud', 'steel-.1', .4), ('thud', 'beams-.05', .4), ('thud', 'can', .45)),
    S('a whole tank.', ('boom', 'tank', .5), ('squeak', 0., .08)),
    S('No explosives.', ('whoosh', 0., .15), ('buzz', 'explosives+.3', .1)),
    S('No engine.', ('whoosh', 0., .15), ('buzz', 'engine+.2', .1)),
    S("So why can't the tank just crush it?", ('rumble', 0., .3), ('thud', 'crush', .5)),
    S('And why did tanks end up wearing it?', ('whoosh', 0., .2), ('pop', 'wearing', .25), ('riser', 'tanks', .1)),
    S('The driver pushes it.', ('rumble', 0., .3), ('thud', 'pushes', .35)),
    S("That's the trap.", ('whoosh', 0., .2), ('ding', 'trap', .15), ('boom', 'trap', .3)),
    S('The beams roll,', ('rumble', 0., .3), ('thud', 'beams', .3), ('thud', 'roll', .35)),
    S('slide under the tank,', ('whoosh', 0., .2), ('buzz', 'under', .06), ('thud', 'tank', .3)),
    S('and lift it up.', ('riser', 0., .2), ('boom', 'up', .35)),
    S("Now it's stuck,", ('rumble', 0., .35), ('squeak', 'stuck', .1)),
    S('with its thin belly showing.', ('whoosh', 0., .15), ('ding', 'belly', .15)),
    S("It's called the Czech hedgehog.", ('sparkle', 'Czech', .12), ('pop', 'hedgehog', .25), ('squeak', 'hedgehog+.3', .07)),
    S('Built in the 1930s,', ('ding', 'built', .12), ('ding', 'in+.12', .1), ('ding', '1930s+.2', .1), ('ding', '1930s+.6', .1)),
    S("to stop Hitler's tanks.", ('whoosh', 0., .15), ('rumble', 0., .35)),
    S("But in 1938, Czechoslovakia's border", ('bell', 0., .12), ('steps', '1938+.4', .1)),
    S('was handed over,', ('flutter', 'handed', .2)),
    S('without a battle.', ('rumble', 0., .25), ('bell', 'battle', .1)),
    S('Later, the Germans put hedgehogs', ('whoosh', 0., .2), ('thud', 'put', .35), ('thud', 'hedgehogs', .35), ('thud', 'hedgehogs+.35', .3)),
    S("on Normandy's beaches.", ('whoosh', 0., .15), ('rumble', 0., .15)),
    S('After D-Day, thick hedgerows', ('whoosh', 0., .2), ('flutter', 'thick', .2), ('pop', 'hedgerows', .2)),
    S('blocked American tanks.', ('rumble', 0., .3), ('thud', 'blocked+.2', .5)),
    S('So soldiers cut up the hedgehogs,', ('fire', 0., .2), ('thud', 'hedgehogs', .35)),
    S('and welded the steel onto their tanks,', ('fire', 0., .22), ('ding', 'steel', .12), ('ding', 'onto', .12), ('ding', 'tanks', .12)),
    S('like teeth.', ('sparkle', 'teeth', .2), ('boom', 'teeth', .25)),
    S('They ripped straight through.', ('rumble', 0., .3), ('boom', 'ripped', .55), ('flutter', 'ripped', .25), ('flutter', 'straight', .2)),
    S('The trap built to stop tanks', ('whoosh', 0., .2), ('rumble', 0., .25)),
    S('was now leading the charge.', ('rumble', 0., .35), ('riser', 0., .12), ('boom', 'charge', .4)),
]
