"""Words, voice and sounds of a 3D film. The pictures are in film3d/src/shots.js (one scene per sentence, same order) and film3d/src/sets.js"""
VOICE, RATE = 'en-US-AndrewNeural', '+3%'   # not used when the project has an own_voice file
MUSIC = 'auto'                              # 'auto' = built-in tune, a file name inside the project, or None
TAIL = .7                                   # seconds after the last word

# sfx: (name, word or seconds, volume); the names are the SFX list in scripts/sound.py, or a file in the folder sfx/
SHOTS = [
    dict(say='Try to tickle yourself.', sfx=[('steps', 0., .12), ('flutter', 'tickle', .15)]),
    dict(say='Nothing happens.', sfx=[('whoosh', 0., .2), ('boing', 'happens', .15)]),
    dict(say='Now let a friend try.', sfx=[('steps', 0., .12), ('flutter', 'friend', .15), ('squeak', 'friend+.2', .1)]),
    dict(say='Your brain predicts your own touch.', sfx=[('whoosh', 0., .2), ('ding', 'predicts', .18)]),
]
