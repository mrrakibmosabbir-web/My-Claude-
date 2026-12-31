"""The Worst Job at the Airplane Factory - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 18, -11.5
TAIL = 1.3
S = lambda say, *sfx: dict(say=say, sfx=[(n + '.wav', a, v) for n, a, v in sfx])     # own sounds: make_sounds.py
SHOTS = [
    S('Your job is to shoot chickens', ('blast', 0., .5), ('zip', .1, .2), ('cluck', 'chickens', .14)),
    S('at airplanes.', ('bonk', 'airplanes', .4), ('boingy', 'airplanes+.15', .14)),
    S("Don't worry,", ('swish', 0., .14)),
    S("they're from the grocery store.", ('wheels', 0., .2), ('beep', 'grocery', .12), ('beep', 'store', .12)),
    S('You load one into a giant cannon.', ('swish', 0., .14), ('squish', 'into', .28), ('clank', 'cannon', .22)),
    S('Boom!', ('blast', 0.05, .55)),
    S('Four hundred miles an hour.', ('jet', 0., .3), ('zip', 'miles', .16)),
    S('The window cracks.', ('bonk', 0., .3), ('glass', 'cracks', .34)),
    S('The engineer screams,', ('swish', 0., .14), ('kettle', 'screams', .13)),
    S('"Do you know what that cost?"', ('paper', 0., .22), ('till', 'cost', .2)),
    S('So they build a stronger one.', ('drill', 0., .14), ('clank', 'stronger', .22)),
    S('Boom!', ('blast', 0.05, .5)),
    S('It cracks again.', ('glass', 'cracks', .32), ('wahwah', 'again', .15)),
    S('Stronger.', ('stomp', 0., .4), ('clank', .25, .2)),
    S('Boom!', ('blast', 0.05, .6)),
    S('This time,', ('bonk', 0., .4)),
    S('the chicken just slides off.', ('slide', 'slides', .17), ('plop', 'off+.2', .28)),
    S('Everybody cheers.', ('cheer', 0., .32), ('party', .1, .16)),
    S('And you go home smelling like soup.', ('swish', 0., .12), ('bark', 'home', .17), ('bark', 'soup', .17), ('bubble', 'smelling', .15)),
    S('You see, real birds', ('swish', 0., .14), ('honk', 'birds', .15)),
    S('hit real planes.', ('bonk', 'hit', .35), ('honk', 'planes', .12)),
    S('So the window has to survive your chicken first.', ('swish', 0., .12), ('stamp', 'first', .4)),
    S("Years later, you're flying on vacation.", ('jet', 0., .14), ('uke', 'vacation', .2)),
    S('Thump!', ('bonk', 0.05, .55), ('honk', .2, .14)),
    S('The captain says,', ('chime', 0., .2)),
    S('"Folks, we just hit a bird.', ('gasp', 'bird', .18)),
    S('The window\'s fine."', ('squeaky', 0., .14), ('tink', 'fine', .22)),
    S('Everyone claps for the captain.', ('claps', 0., .34)),
    S('And you quietly whisper,', ('swish', 0., .08)),
    S('"Thank you, chicken."', ('harp', 'thank', .15), ('cluck', 'chicken+.55', .13)),
]
