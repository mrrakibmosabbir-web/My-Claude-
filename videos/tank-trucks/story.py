"""The Most Boring Trucks in World War 2 - words and sounds; pictures are in film3d/src"""
VOICE, RATE = 'en-US-AndrewNeural', '+0%'   # source_voice.mp3 is used, see prep_voice.py
MUSIC = 'march.wav'
TAIL = 1.3
S = lambda say, *sfx: dict(say=say, sfx=list(sfx))
ALL = [
    S('A movie director walked up to a tank', ('steps', 0., .16), ('rumble', 0., .2)),
    S('and dressed it as a truck.', ('whoosh', 0., .2), ('flutter', 'dressed', .2), ('thud', 'truck', .5), ('pop', 'truck+.1', .2)),
    S('The tank commander stared at the canvas.', ('pop', 'commander', .22), ('squeak', 'stared', .08)),
    S('"You want me to fight in a costume?"', ('whoosh', 0., .12), ('boing', 'costume+.2', .16)),
    S('But this was Egypt, 1942.', ('whoosh', 0., .2), ('thud', 'Egypt', .35)),
    S('The desert was flat,', ('whoosh', 0., .15), ('squeak', 'flat', .06)),
    S('and enemy planes photographed everything.', ('rumble', 0., .35), ('tick', 'photographed', .4), ('tick', 'everything', .4)),
    S("You can't hide hundreds of tanks out here.", ('whoosh', 0., .2), ('buzz', 'hide+.1', .1), ('rumble', 0., .15)),
    S('So the director said, "Don\'t hide them.', ('pop', 0., .15), ('ding', "don't", .12)),
    S('Make them boring."', ('flutter', 0., .2), ('ding', 'boring', .15)),
    S('First, he parked ordinary trucks near the front.', ('whoosh', 0., .15), ('rumble', 0., .3), ('thud', 'parked', .25)),
    S('Every morning, a German officer checked the photos.', ('bell', 0., .1), ('flutter', 'checked', .16)),
    S('"Trucks."', ('tick', 0., .4)),
    S('Next morning. "Still trucks."', ('flutter', 0., .22), ('tick', 'still', .35)),
    S('Soon, he barely looked.', ('whoosh', 0., .15), ('flutter', 'barely', .15)),
    S('Then one night, the trucks drove out,', ('bell', 0., .12), ('rumble', 'the', .35)),
    S('and the tanks rolled in, wearing their costumes.', ('rumble', 0., .4), ('squeak', 'rolled', .07), ('sparkle', 'costumes', .12)),
    S('And where the tanks used to be, he left fakes,', ('whoosh', 0., .15), ('steps', 0., .18), ('thud', 'fakes', .3), ('boing', 'fakes+.1', .15)),
    S('made of cloth and palm leaves.', ('flutter', 'cloth', .2), ('flutter', 'palm', .2), ('boing', 'leaves', .12)),
    S('In the morning, the officer counted.', ('bell', 0., .1), ('tick', 'officer', .3), ('tick', 'counted', .3)),
    S('Tanks, still far away.', ('whoosh', 0., .12), ('ding', 'away', .12)),
    S('Trucks, still trucks.', ('whoosh', 0., .12), ('ding', 'trucks', .12)),
    S('Nothing had moved.', ('squeak', 'nothing', .08), ('sparkle', 'moved', .12)),
    S('Down south, he spotted a water pipeline,', ('whoosh', 0., .2), ('ding', 'spotted', .12)),
    S('weeks from finished.', ('whoosh', 0., .12), ('squeak', 'finished', .07)),
    S('"Relax," he laughed.', ('thud', 0., .25)),
    S('"No water, no attack."', ('pop', 'water', .18), ('pop', 'attack', .2)),
    S('The pipeline was fake, too.', ('whoosh', 0., .15), ('boing', 'fake', .22), ('ding', 'too', .12)),
    S('You see, your brain stops noticing', ('whoosh', 0., .2), ('sparkle', 'brain', .12)),
    S('whatever never changes,', ('tick', 0., .3), ('tick', 'never', .3), ('tick', 'changes', .3)),
    S('like the hum of your fridge.', ('buzz', 'hum', .05), ('pop', 'fridge', .15)),
    S("The director didn't make the tanks invisible.", ('sparkle', 'director+.2', .15), ('pop', 'tanks', .2), ('buzz', 'invisible+.3', .1)),
    S('He made them not worth looking at.', ('rumble', 0., .3), ('squeak', 'looking', .06)),
    S('Then, one October night,', ('bell', 0., .15), ('riser', 'October', .1)),
    S('hundreds of guns opened fire.', ('boom', 0., .45), ('boom', 'guns', .5), ('boom', 'opened', .5), ('boom', 'fire', .6)),
    S('The costumes came off,', ('flutter', 'costumes', .2), ('whoosh', 'came', .3), ('thud', 'off', .4)),
    S('and the tanks rolled forward.', ('rumble', 0., .5), ('boom', 'forward', .4)),
    S("The officer's phone rang.", ('alarm', 'phone', .13)),
    S('"Sir, we\'re under attack!"', ('boom', 0., .35), ('boom', 'attack', .4)),
    S('"By what?"', ('whoosh', 0., .15)),
    S('"Trucks."', ('boom', 'trucks', .45), ('rumble', 0., .4)),
]

# The short cut: these scenes (counted from 1) are left out, and SKIP drops the first words of a scene. CUT = False gives the full 66 s film.
CUT = True
DROP = {3, 5, 6, 18, 19, 21, 24, 25, 26, 27, 28, 32, 33} if CUT else set()
SKIP = {7: 1} if CUT else {}
IDS = [i for i in range(1, len(ALL) + 1) if i not in DROP]
SHOTS = [dict(ALL[i - 1], say=' '.join(ALL[i - 1]['say'].split()[SKIP.get(i, 0):])) for i in IDS]
