"""Why Did She Build a Road to Nowhere? - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 18, -12
TAIL = 1.7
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
    # the truck
    S('Up the hill, a giant truck', ('rumble', 0., .42)),
    S('had lost its brakes.', ('squealb', 0., .2), ('snap', 'brakes-.05', .5)),
    S('And it was heading straight for his beach.', ('rumble', 0., .3), ('bighorn', 1.1, .34)),
    S('He ran.', ('runs', 0., .4), ('yelp', .05, .26)),
    S('The truck hit the gravel.', ('smash', 'hit', .6), ('gravel', 'hit+.05', .44)),
    S('And its wheels started to sink.', ('grindg', 0., .36)),
    S('Deeper.', ('sinkg', 0., .36)),
    S('Slower.', ('slowd', 0., .3)),
    S('Stopped.', ('boop', .28, .44), ('hiss', .5, .22)),
    S('The driver was fine.', ('sip', .1, .2), ('yay', 'fine', .26)),
    S('You see, on long hills,', ('popA', .05, .24), ('rumble', .2, .2)),
    S('truck brakes can get too hot', ('sizz', .2, .28)),
    S('and fail.', ('clatter', 'fail-.05', .44), ('pfff', 'fail', .3)),
    S('Loose gravel grabs the wheels,', ('grindg', 0., .2), ('squeaks', 'grabs-.1', .3)),
    S('and stops the truck.', ('slowd', .1, .26), ('hiss', 'truck', .22)),
    S("It's called a runaway truck ramp.", ('thump', .08, .44), ('hammer', 'ramp', .4)),
    S('So what was the truck carrying?', ('hmm2', .2, .14), ('gulp', 'carrying', .4)),
    S('She opened the back.', ('door2', 'opened', .44)),
    S("It was the boss's palm trees.", ('leafs', .0, .4), ('ukes', 'palm', .34), ('wah2', 'trees+.5', .28)),
]
