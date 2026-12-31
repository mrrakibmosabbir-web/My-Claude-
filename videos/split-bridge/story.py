"""She Cut Her New Bridge in Half - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC, MUSIC_GAP, LOUD = 'tune.wav', 18, -11.5
TAIL = 1.75
S = lambda say, *sfx: dict(say=say, sfx=[(n + '.wav', a, v) for n, a, v in sfx])     # own sounds: make_sounds.py
SHOTS = [
    S('She built a brand new bridge.', ('pop', 0., .34), ('rev', .0, .2), ('rev', 'new', .16)),
    S('Then she sawed', ('grind', 0., .34)),
    S('it in half.', ('crack', 'half', .5), ('stretch', 'half+.12', .16)),
    S('Her boss nearly fainted.', ('water', 0., .12), ('birds', 'nearly', .13), ('fall', 'fainted', .2)),
    S('"I paid for one bridge, not two!"', ('grumble', 0., .16), ('stampf', 'two', .3)),
    S('So that night,', ('crickets', 0., .16), ('sneak', .02, .2)),
    S('he sneaked back,', ('crickets', 0., .14), ('squeal', 0., .1), ('sneak', 'sneaked', .16)),
    S('and filled the gap with cement.', ('pour', .1, .3), ('glop', 'cement', .26)),
    S('Smooth. Perfect.', ('scrape', 0., .22), ('mwah', 'perfect+.25', .2), ('sparkle', 'perfect', .12)),
    S('He was so proud,', ('dreamy', 0., .16)),
    S('he signed it.', ('scratch', 0., .28), ('dot', 'it', .22)),
    S('Then came the hottest day of summer.', ('sizzle', 0., .16), ('riser', .2, .1), ('glop', 'summer+.42', .3)),
    S('And the bridge started to grow.', ('groan', .1, .26), ('stretch', 'grow', .13)),
    S('But now it had nowhere to go.', ('groan', 0., .24), ('strain', .2, .2), ('tick', 'nowhere', .24), ('tick', 'go', .28)),
    S('Boom!', ('boom', 0., .75), ('rubble', .25, .26)),
    S('The road popped up like a tent.', ('skid', 0., .2), ('horn', 'up', .13)),
    S('By lunchtime, someone was camping in it.', ('fire', 0., .2), ('fire', 1.3, .2), ('banjo', 'camping', .16)),
    S('You see, bridges stretch when they get hot.', ('swipe', 0., .16), ('sizzle', 'stretch', .14), ('stretch', 'stretch', .16)),
    S('That little gap gives them room.', ('ping', 'gap', .16), ('sigh', 'room', .16)),
    S("It's called an expansion joint.", ('swipe', 0., .14), ('ping', 'expansion', .18)),
    S("It's the bump bump you feel when you drive across.", ('engine', 0., .16), ('bump', 'bump', .5), ('bump', 'bump+.36', .5), ('engine', 1.2, .13)),
    S('So who filled it in?', ('dundun', 0., .24)),
    S('The boss had no idea.', ('whistle', .05, .13)),
    S('"Must\'ve been vandals," he said.', ('swipe', 0., .12), ('clang', "vandals+.48", .26)),
    S('Then she pointed', ('swipe', 'pointed', .2)),
    S('at the signature.', ('sting', 0., .28), ('fall', 'signature+1.05', .2), ('stampf', 'signature+1.5', .45)),
]
