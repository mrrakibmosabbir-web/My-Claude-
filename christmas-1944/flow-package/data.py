FPS = 30
VO = ("Christmas Eve, 1944. Three American soldiers are hiding in a German mother's cabin. Then... a knock. Four German soldiers. "
      "Sheltering the enemy means death. But Elisabeth Vincken doesn't lie. \"It's Christmas Eve. There will be no shooting here.\" "
      "Slowly, both sides give up their guns. Seven enemies share one small table. A German with medical training even treats a wounded American. "
      "By morning, they shake hands, and walk away alive. Fifty years later, her son found one of those Americans. He said, \"Your mother saved my life.\"")

STYLE = ("Style: professional 2D historical animation still, hand-painted gouache background, clean tapered dark-brown ink linework, two-tone cel shading, "
         "realistic adult proportions about seven heads tall, natural hands with five fingers, small expressive eyes with visible irises, restrained believable emotion, "
         "fine film grain. Vertical 9:16 composition, faces in the upper two thirds, lower quarter calm and uncluttered. Plain unmarked uniforms, no lettering anywhere in the image.")
RULES = ("Keep every face, costume, colour and line exactly as in the start frame. Full 2D animation with secondary motion in cloth, hair and breath. "
         "Hands keep five fingers and objects stay solid. Lips stay closed, nobody speaks. The action begins on the first frame. One continuous shot, no cuts, no on-screen text. "
         "Audio: natural ambient sound only, no speech, no music.")

# id: name, tag used in prompts, short role, lock, notes
CH = {
 'C1': ('Elisabeth Vincken', 'the mother', "woman of about forty, 165 cm, sturdy slim build, oval face with soft cheekbones and faint lines beside grey-green eyes, straight nose, chestnut-brown hair in one braid pinned around her head like a crown, dark plum long-sleeved wool dress to mid-calf, brick-red knitted shawl crossed over her chest and tied at the back, cream linen apron with one mended patch on the right, brown leather lace-up shoes", 'Brick red belongs to her alone. No other character wears it.', ['#8E2F2A', '#4B2B45', '#EFE3C9', '#6A4024']),
 'C2': ('Fritz, age 12', 'the boy', "twelve-year-old boy, 145 cm, thin, round face, light blue eyes, ash-blond hair parted on his left with one lock falling on his forehead, small mole under his left eye, navy wool sweater with a grey patch on the left elbow, brown leather braces, grey wool trousers, thick grey socks, brown boots", 'The mole under the left eye and the navy sweater return on old Fritz.', ['#22385C', '#D8C48E', '#7A7C80', '#5C3A22']),
 'C3': ('Ralph, young', 'the American sergeant', "American soldier aged 24, 180 cm, broad shoulders, square jaw with a small chin cleft, warm brown eyes, thick straight dark-brown eyebrows, short dark-brown hair, light stubble, olive-drab wool overcoat with the collar turned up, khaki scarf, tan canvas leggings, brown boots", 'Chin cleft and straight brows are how viewers recognise him in 1996.', ['#5F6238', '#A39163', '#3B2A20', '#7B6A48']),
 'C4': ('The wounded American', 'the wounded American', "American soldier aged about 21, 176 cm, lean, narrow freckled face, copper-red wavy hair, pale green eyes, olive-drab field jacket open over a tan wool shirt, olive wool trousers, a wide cream cloth bandage around his right thigh, bareheaded in every shot", 'He never stands or walks. He sits, lies or is carried.', ['#B4602F', '#6B6B40', '#C2A878', '#EFE6D2']),
 'C5': ('The third American', 'the third American', "American soldier aged about 26, 172 cm, stocky, broad face, black hair, black moustache trimmed short, dark brown eyes, olive-drab wool overcoat, brown leather gloves", 'Knitted cap and moustache keep his silhouette different from Ralph.', ['#585B35', '#1F1B1A', '#6D4A2D', '#8B7B55']),
 'C6': ('The German corporal', 'the German corporal', "German soldier aged about 24, 178 cm, lean, long face, high cheekbones, tired blue-grey eyes, light-brown hair cropped at the sides, long field-grey double-breasted wool greatcoat with plain metal buttons, dark green collar, black leather gloves, black boots", 'Cloth cap outdoors, never a helmet. He owns the compass.', ['#5E6A62', '#33423A', '#8A7355', '#1D1E1F']),
 'C7': ('The German with medical training', 'the German medic', "German soldier aged about 22, 175 cm, slender, gentle narrow face, round thin wire-rimmed glasses, hazel eyes, dark-blond side-parted hair, field-grey wool tunic with the sleeves rolled to the forearm, grey knitted scarf, bare careful hands", 'Glasses, rolled sleeves, bare hands, bareheaded indoors. No armband or red cross.', ['#66726A', '#A98C55', '#8D9294', '#E7D9BE']),
 'C8': ('The two younger Germans', 'the two younger German soldiers', "two very young German soldiers aged about 18: the first tall and thin with light-blond hair, pale eyebrows and a field-grey greatcoat too long in the sleeves; the second short with a round face, dark-brown hair, red cold cheeks and a grey wool scarf wrapped high around his neck", 'The tall one and the short one. Oversized coats show their age.', ['#6B766F', '#C9B47C', '#4A3427', '#94999B']),
 'C9': ('Fritz, 1996', 'old Fritz', "man aged 63, 172 cm, slightly stooped, round face, light blue eyes, small mole under his left eye, thick silver hair parted on his left with one lock falling on his forehead, navy wool cardigan over a white shirt, grey trousers, brown leather shoes", 'Same parting, same lock, same mole, same navy as the boy.', ['#22385C', '#C9CBCF', '#F1EEE6', '#5C3A22']),
 'C10': ('Ralph, 1996', 'old Ralph', "man aged 76, broad frame grown thin, square jaw with a small chin cleft, warm brown eyes, straight white eyebrows, thin combed white hair, no glasses, olive-green knitted cardigan over a cream shirt, tan wool blanket over his knees, aged hands with visible veins", 'Same cleft, same straight brows, same olive as the sergeant.', ['#5F6238', '#F0E8D6', '#A98F68', '#E9E9E6']),
}
HAT = {'C3': 'steel M1 helmet with a small-mesh net', 'C5': 'olive knitted wool cap with a short brim', 'C6': 'plain field-grey cloth cap with a short peak', 'C7': 'plain grey steel helmet', 'C8': 'plain grey steel helmets on both'}
SHORT = {k: v[1] for k, v in CH.items()}
GROUPS = [
 ('G1', 'American line-up', ['C3', 'C4', 'C5'], 'Ralph stands left, the wounded American sits on a wooden stool in the middle, the third American stands right'),
 ('G2', 'German line-up', ['C6', 'C7', 'C8'], 'from left to right: corporal, medic, the tall young soldier, the short young soldier; exactly four people'),
 ('G3', 'Mother and son', ['C1', 'C2'], 'the mother stands left, the boy stands right and reaches her shoulder'),
]
ENV = {
 'E1': ('Cabin, night exterior', "A small one-storey hunting cabin of dark weathered logs in a narrow clearing of tall black spruce, Hurtgen Forest, Germany, December 1944. Steep snow-covered roof, one stone chimney with thin smoke, one plank door in the centre, one small shuttered window to its left leaking a single line of candle light. Deep untouched snow, light falling snow, low cloud, cold blue-green moonlight. Empty of people."),
 'E2': ('Cabin, interior', "Interior of one small log cabin room at night, December 1944. Fixed layout: stone hearth with a low fire on the left wall, small scrubbed oak table with one candle in the centre, plank door with an iron latch on the right side of the back wall, one frosted window with a plain linen curtain beside the door, a straw mattress on the floor near the hearth, an iron pot, two stools and a bench. Low beams, warm firelight, deep brown shadows. Empty of people."),
 'E3': ('Cabin, dawn exterior', "The same small hunting cabin, same door, chimney, shuttered window and spruce clearing as the night reference, now at a pale winter dawn. Soft peach light low between the trunks, long blue shadows, fresh snow with trampled footprints at the door, still air, thin mist. Empty of people."),
 'E4': ('Reunion room, 1996', "A quiet, modest sitting room in Maryland, January 1996. A tall window on the left with bright winter light and a bare tree outside, a high-backed olive-brown armchair on the right facing left, a small side table with a lamp and a glass of water, a plain wooden chair opposite, pale cream walls, beige carpet. Lived-in and clean. Empty of people."),
}
PROP = ('P1', 'The compass', "Prop sheet on a plain light-grey background: one worn brass military pocket compass from the 1940s, about 5 cm wide, hinged round lid, scratched black dial with a pale needle, a short frayed brown cord on the ring, one deep curved scratch across the lid. Show it four times: closed front, open three-quarter, side, and lying in an open palm for scale. No lettering or emblem on the lid.")

S = []
def sc(end, title, vo, purpose, fix, refs, env, img, act, face, body, cam, envm, light, sfx, trans, end_img=None, gen=4, who=None):
    a = S[-1]['b'] if S else 0
    S.append(dict(n=len(S) + 1, a=a, b=round(end * FPS), title=title, vo=vo, purpose=purpose, fix=fix, refs=refs, env=env, img=img, act=act, face=face, body=body,
                  cam=cam, envm=envm, light=light, sfx=sfx, trans=trans, end_img=end_img, gen=gen, who=who))

sc(1.23, 'Not a sound', 'Christmas Eve,', "Stop the scroll with a human face in danger. The question 'who is she hiding?' lands inside the first second.",
   'The old film opened on an empty cabin and nobody appeared for 2.9 seconds.', ['C1', 'G1'], 'E2',
   "Extreme close-up of the mother, face lit from below by one candle she shields with her hand, the index finger of her other hand rising to her lips. Behind her left shoulder, soft and out of focus in the dark, three American soldiers crouch by the hearth, looking at her.",
   "The mother snaps her eyes to the right, toward the door, and presses her finger to her lips.", "Eyes widen, then hold still; brows drawn up and together; lips pressed shut.",
   "Her shoulders lift on one sharp held breath; the hand around the candle tightens; the three men behind her freeze.",
   "Fast short push-in from close-up to eyes and fingertip, settling within half a second.", "Candle flame bends toward her as she moves; wax glints; faint breath vapour.",
   "One warm candle from below, everything behind her falls into brown-black. Tense, intimate.", "Sharp inhale at 0.0 s, candle flutter, one low sub-bass hit.", 'Hard cut on the word "1944".')
sc(2.87, 'A boot in the snow', '1944.', 'Place, date and threat in one image: someone is already walking toward that light.',
   'The old wide shot had no story: a bare snowfield filled the lower half and nothing moved toward the cabin.', ['C6'], 'E1',
   "Low camera at snow level. In the near left foreground one black leather soldier's boot and the hem of a field-grey greatcoat are stepping into fresh snow. Beyond it, small in the middle distance, the lone cabin with one thin line of candle light. Black spruce trunks frame both sides.",
   "The boot sinks into deep snow, the coat hem swings past, and the leg leaves the frame, revealing the cabin.", "No face visible.",
   "One heavy, tired step with real weight; snow compresses and crumbles around the boot.", "Slow glide forward at snow level toward the lit window.",
   "Falling snow drifts right to left; snow powder kicks up; chimney smoke leans in the wind; a faint, distant orange artillery flicker behind the treetops.",
   "Cold blue-green moonlight against one tiny warm light. Lonely and threatening.", "Deep snow crunch at 1.3 s, low wind, two distant artillery thuds.", 'Match cut from the lit window to firelight inside.', who=[])
sc(4.67, 'Three enemies by the fire', 'Three American soldiers are hiding', 'Count them. Three men, one hurt, all afraid.',
   'The old soldiers squatted with hands on hips and the outer two faces were cut by the frame.', ['G1'], 'E2',
   "Medium shot inside the cabin at the left hearth wall. The wounded American lies propped on the straw mattress in the centre with his bandaged right leg stretched out. The American sergeant kneels at left with one hand on his shoulder. The third American crouches at right, back against the logs, listening. All three complete faces are visible in a tight triangle.",
   "The sergeant steadies the wounded man, who shifts his bandaged leg and swallows a groan; the third American turns his head toward the door.", "Sergeant alert and protective; wounded man winces, jaw tight; third man wary, eyes moving.",
   "Shallow quick breathing; the sergeant's hand presses down gently on the shoulder; melted snow drips from a coat.", "Slow lateral drift from left to right, ending on the third man's look toward the door.",
   "Fire flickers on the logs; embers rise; damp coats steam slightly.", "Warm low firelight from the left, deep shadow on the right. Hiding, not resting.", "Fire crackle, cloth rustle, one stifled breath.", 'Follow the look: cut on his head turn.')
sc(6.47, "A mother's cabin", "in a German mother's cabin.", 'Meet Elisabeth and Fritz. She stands between the men and the door.',
   'The old Elisabeth arrived late, her candle overlapped her headscarf and a tree seemed to grow from the boy\'s head.', ['G3', 'C3'], 'E2',
   "Medium-wide shot. The mother stands in the centre of the room, her right arm around the boy who presses against her side. In the left foreground, out of focus, the dark-haired head and olive shoulder of the American sergeant, seen from behind. The closed plank door is behind them on the right.",
   "The mother draws the boy closer and looks from the soldiers to the door.", "Mother calm on the surface, eyes worried; the boy looks up at her, frightened but trusting.",
   "Her hand strokes the boy's shoulder once and stops; his fingers grip her apron; her weight shifts so that her body covers him.", "Gentle push-in from medium-wide to medium, rising slightly to her eye level.",
   "Firelight sways across her apron; snow brushes the frosted window behind.", "Firelight on her left cheek, cold blue window light on the right: she is between two worlds.", "Fire crackle low, wind against the wall, a floorboard creak.", 'Straight cut. Let the room go quiet.', who=['C1', 'C2'])
sc(7.57, 'Everyone stops breathing', 'Then... a', 'A held beat of silence, so the knock can hurt.',
   'The old shot used cartoon sweat drops and goggling eyes.', ['C2'], 'E2',
   "Close-up at table height. The boy's hand is lowering a wooden spoon toward a tin bowl beside the single candle; his face is just behind, half lit. The dark door is out of focus behind him on the right.",
   "The boy's hand stops in mid-air and he slowly lifts his eyes toward the door.", "Curiosity drains into fear; lips part very slightly without speaking.",
   "Complete stillness except one slow blink and a tremble in the spoon.", "Very slow push-in past the candle toward his eyes.", "The candle flame stands perfectly straight, then leans once in a draught.",
   "One candle, dark room, no fire visible. Suspended.", "Drop all sound to near silence; only a clock-like drip and his breath.", 'Hard cut exactly on "knock".')
sc(8.70, 'The knock', 'knock.', 'The turn of the story. The sound must land on the word.',
   'The old door shook alone with comic sound arcs and nobody reacted.', ['C1'], 'E2',
   "Interior, medium shot. The heavy plank door with an iron latch fills the right two thirds of the frame. The mother stands in profile at the left edge, close to the camera, facing the door, one hand half raised.",
   "The door jolts three times against its latch; the mother flinches at the first blow, then holds herself still.", "Flinch, then a swallow, then resolve.",
   "Her raised hand recoils to her shawl; her shoulders jump once and lower.", "Tiny camera jolt on the first impact, then a slow push toward the latch.", "Snow dust falls from the lintel with each blow; the iron latch rattles; candle light shivers on the planks.",
   "Warm light on her, a cold blue line under the door broken by the shadows of boots.", "Three heavy knocks: 7.57, 7.80 and 8.03 s. Latch rattle. No music.", 'Cut through the door to the other side.')
sc(10.50, 'Four German soldiers', 'Four German soldiers.', 'Reveal the danger as four cold, exhausted young men, not monsters.',
   'The old four marched on the spot with rifles floating across them, and a white flash hid the start of the line.', ['G2'], 'E1',
   "Low-angle medium-wide shot outside the cabin door at night, looking up from the doorstep. The German corporal stands in front with his gloved fist just leaving the door. Behind him, spaced clearly so all four full faces are visible: the medic, the tall young soldier and the short young soldier. Rifles hang slung on leather straps from their shoulders, muzzles up.",
   "The corporal lowers his fist and straightens; the tall young soldier shifts his rifle strap; the short one hunches against the cold.", "Corporal guarded; medic exhausted; the two young ones cold and uneasy.",
   "Heavy tired breathing; weight moves from foot to foot; snow slides off a shoulder.", "Slow rise from boots to faces, finishing on the corporal's eyes.", "Dense snow falls across the frame; breath clouds; coat hems move in the wind.",
   "Cold moonlight from behind, a thin warm line from the door crack across their faces.", "Boots settling in snow, leather creak, wind; low drone enters.", 'Cut back inside on the corporal\'s stare.')
sc(12.93, 'What it could cost', 'Sheltering the enemy means death.', 'Make the price visible: evidence in the room, armed men at the window.',
   'The old Elisabeth faced the camera without moving while the frame turned red.', ['C1', 'C3'], 'E2',
   "Interior. In the sharp left foreground an American steel helmet with a net lies on the oak table in plain view. The mother stands behind it in medium close-up, looking down at it. In the frosted window behind her, the blurred shadows of soldiers with slung rifles.",
   "The mother sees the helmet, looks up toward the door, closes her eyes for one second, then opens them, decided.", "Dread, then acceptance, then quiet determination.",
   "Her fingers touch the helmet rim and withdraw; she draws the shawl tighter; her chin rises.", "Focus and camera move from the helmet to her face in one slow push-in.", "Shadows pass slowly across the frosted glass; the candle gutters and recovers.",
   "Candle warm on the helmet, cold window behind; the room darkens slightly on the word death.", "Low cello-like drone rising, one heartbeat at 11.6 s, a single dull thud on \"death\" (12.08 s).", 'Cut on her first step toward the door.', who=['C1'])
sc(15.23, 'She opens the door', "But Elisabeth Vincken doesn't lie.", 'Her courage. She meets a rifle with a straight look.',
   'The old shot kept her tiny between two helmets, so her decision could not be read.', ['C1', 'C6'], 'E1',
   "Side-on medium two-shot at the cabin threshold. The mother stands on the left in the doorway with warm light behind her. The German corporal stands on the right in the falling snow. A clear gap of cold air separates them. The plank door is half open.",
   "The door swings fully open, the mother steps forward onto the threshold and looks straight at the corporal without looking away.", "Mother steady and honest, no smile; corporal surprised, eyes narrowing, then searching her face.",
   "Her back straightens; one hand stays on the door edge; the corporal's glove tightens on his rifle strap.", "Slow quarter arc around them, drawing closer to her face.", "Warm light spreads across the snow as the door opens; snowflakes glow as they cross it; her shawl fringe moves.",
   "Exact split: firelight on her, moonlight on him.", "Hinge creak at 13.0 s, wind opens up, drone holds.", 'Hold eye contact, cut to his side.',
   "The same two-shot, door now fully open. The mother stands on the threshold in a medium close-up at left, eyes locked on the corporal at right; warm light reaches his face.")
sc(16.50, 'He hears it', "\"It's Christmas Eve.", 'Play the line on the listener. The words change him.',
   'The old mouth flapped at random over a male narrator, and her half-closed eyes read as smug.', ['C6', 'C1'], 'E1',
   "Over-the-shoulder close shot. The back of the mother's braided head and brick-red shawl fill the soft left foreground. The German corporal's face is sharp at right, snow on his cap and eyelashes, warm light on his cheeks.",
   "The corporal's hard stare loosens; he blinks and glances past her toward the warmth, then back.", "Suspicion softens into homesickness.",
   "His jaw unclenches; a long breath leaves him; his shoulders drop slightly.", "Almost still, with a very slow push toward his eyes.", "Snow melts to one drop on his cheek; breath vapour drifts through the warm light.",
   "Warm doorway light from the left finds his face for the first time.", "Wind drops away; one distant soft church-like bell tone.", 'Reverse angle to her.')
sc(18.73, 'No shooting here', 'There will be no shooting here."', 'The moral centre. She rules this room without raising a hand in anger.',
   'The old ray-burst turned the most serious line into a comic poster, and her fingers looked like a fork.', ['C1', 'G2'], 'E1',
   "Frontal medium shot from just behind the soldiers. The mother stands centred in the lit doorway, one open palm raised at chest height, five clear fingers. Out-of-focus German shoulders and slung rifles frame her left and right.",
   "The mother raises her open palm and lowers it slowly, palm down; at the frame edges the rifle muzzles sink out of view.", "Unshaken, serious and kind; eyes moving from one man to the next.",
   "Feet planted on the threshold; the arm moves from the shoulder with weight; the apron settles.", "Slow push-in between the two soldiers until she fills the frame.", "Snowfall thins; firelight behind her pulses gently; the shawl fringe stirs.",
   "Warm backlight outlines her; soft fill on her face so the expression stays readable.", "Silence under the line, then one leather strap creak at 18.2 s.", 'Match cut from her lowering palm to a rifle being lowered.', who=['C1'])
sc(21.57, 'Both sides disarm', 'Slowly, both sides give up their guns.', 'One action, two uniforms, the same gesture.',
   'The old rifles floated through the air and a pile was already there before anyone let go.', ['C3', 'C6', 'C1'], 'E1',
   "Symmetrical medium shot at the front wall of the cabin beside the door. At left the American sergeant, at right the German corporal, each holding his own rifle upright by the barrel with both hands, facing the log wall. The mother watches from the doorway between them. The wall is still empty.",
   "Together, both men lean their rifles upright against the log wall, let go and step back; the mother gives one small nod.", "Both men wary, eyes on each other, then relieved; mother watchful.",
   "The rifle butts sink into the snow before the hands release; each man opens his empty hands; shoulders loosen.", "Slow pull-back that keeps both men equal in the frame.", "Snow shakes from the rifles; breath clouds from both sides meet in the middle.",
   "Warm door light in the centre, cold blue at both edges.", "Two wooden knocks as the butts settle (20.8 and 21.1 s), snow crunch, music box motif begins.", 'Warm dissolve, 8 frames, no white flash.',
   "The same shot. Both rifles now lean side by side against the log wall. The American sergeant and the German corporal stand a step back with empty open hands, looking at each other; the mother stands between them in the doorway.")
sc(24.37, 'One small table', 'Seven enemies share one small table.', 'The impossible picture. Viewers must be able to count seven faces.',
   'The old camera retreated until two helmets hid the others, and nobody ate.', ['G1', 'G2', 'C1'], 'E2',
   "High three-quarter view of the small oak table, filling the frame. Seven soldiers sit in a tight horseshoe open toward the camera, every face visible, all bareheaded: the three Americans along the left side, the wounded one nearest the hearth with his leg resting on a stool; the four Germans along the right side. In the centre a small roasted rooster and a bowl of steaming potatoes, one candle, one bottle of wine. The mother stands at the far end, setting down a plate. Exactly eight people.",
   "The tall young German passes the bowl of potatoes across the table to the third American, who takes it and nods; the others begin to eat.", "Shy, hungry, careful; the first small smiles appear.",
   "Hands reach, shoulders bump because the table is too small, a spoon is offered; each person has a separate small movement.", "Slow descending push-in from high angle to table level.", "Steam curls from the potatoes; candle flame sways; firelight moves on the faces.",
   "Golden candle and hearth light, the warmest scene of the film.", "Spoons on tin, chair creak, fire; music box plays the Silent Night melody softly.", 'Cut on the medic\'s look toward the bandage.')
sc(26.13, 'He notices the wound', 'A German with medical training even', 'Turn from truce to mercy. One man chooses to help.',
   'The old wounded man was cut off by the frame edge for the first second.', ['C7', 'C4'], 'E2',
   "Medium two-shot beside the hearth. The wounded American sits at left on a stool, complete in frame, his bandaged right leg stretched on a second stool. The German medic at right is lowering himself onto one knee beside the leg, holding a roll of clean cloth. A bowl of steaming water stands on the floor.",
   "The medic kneels, adjusts his glasses with the back of his wrist and looks up at the wounded man for permission; the wounded man nods once.", "Medic concentrated and gentle; wounded man uncertain, then trusting.",
   "The knee settles with weight; the wounded man's grip on the stool edge loosens.", "Slow drop from standing height to the kneeling man's eye level.", "Steam rises from the bowl; sparks drift in the hearth.",
   "Firelight from the left, soft rim on the glasses, lenses clear so the eyes stay visible.", "Water drip, cloth unrolling, fire; music continues softly.", 'Cut on the nod, straight to the hands.')
sc(28.03, 'Careful hands', 'treats a wounded American.', 'Proof in close-up: enemy hands healing.',
   'The old leg looked like a machine part and pain turned into a grin in one frame.', ['C7', 'C4'], 'E2',
   "Close-up of the medic's two bare hands winding clean cream cloth around the wounded man's trousered thigh. The medic's face is soft at upper right, the wounded man's face soft at upper left. Both hands clearly show five fingers. No blood visible.",
   "The hands pass the cloth once around the leg, smooth it flat and tuck in the end; then one hand rests on the knee for a moment.", "In soft focus, the wounded man's tight face eases into tired relief.",
   "The leg tenses at the first touch, then relaxes.", "Locked close-up with a slow tilt up from the hands to the wounded man's face.", "Firelight moves over the cloth weave; tiny embers in the background.",
   "Warm, low, close. The rest of the room falls away.", "Cloth sliding, one long exhale at 27.4 s.", 'Dissolve, 10 frames, from firelight to dawn light.')
sc(29.97, 'A handshake at dawn', 'By morning, they shake hands,', 'Friendship made physical, and the compass changes owner.',
   'The old hands merged into one black dot.', ['C3', 'C6', 'P1'], 'E3',
   "Medium two-shot in the snow outside the cabin at dawn. The American sergeant at left and the German corporal at right face each other in profile, right hands a few centimetres apart about to clasp. In his left hand the corporal holds out the open brass compass at chest height.",
   "The two men clasp right hands and shake firmly once; the corporal then puts the compass into the sergeant's left palm.", "Respectful, moved, no wide grins; the sergeant looks down at the compass, then up.",
   "The handshake starts from the shoulder; five fingers wrap around each hand; the corporal closes the sergeant's fingers over the compass.", "Begin on the hands, rise slowly to both faces.", "Breath glows in the low sun; a little snow slips from a branch behind them.",
   "First peach daylight from the right, long blue shadows. Clean and hopeful.", "Glove on glove at 29.1 s, small metal click of the compass, one bird, music swells slightly.", 'Cut on the hands parting.')
sc(31.73, 'Two directions', 'and walk away alive.', 'Seven men leave alive. Let the audience see all of them.',
   'The old wounded man walked unaided, arms crossed faces like pipes, and a white flash cut the ending.', ['G1', 'G2', 'G3'], 'E3',
   "High wide shot of the clearing at dawn with the cabin in the centre. To the left, the American sergeant and the third American carry the wounded American on a stretcher made of two wooden poles and a white tablecloth, walking away. To the right, the four Germans walk away in single file. The mother and the boy stand in the open doorway. Exactly nine people, all complete in frame.",
   "Both groups walk steadily away in opposite directions; the wounded man lifts one hand in farewell; the last German turns his head and raises a hand too.", "Seen small: calm and tired. The boy leans on his mother.",
   "Real walking weight, feet sinking in snow; the stretcher sways with the carriers' steps.", "Slow crane up and back, opening the empty forest around the cabin.", "Two fresh trails grow in the snow; thin mist moves between trunks; chimney smoke rises straight.",
   "Peach sunlight through the trees, soft long shadows.", "Two sets of footsteps fading apart, light wind, music resolves.", 'Slow dissolve, 12 frames, snow light to window light.')
sc(33.80, 'Fifty years later', 'Fifty years later, her son', 'Recognise the boy in the old man at once.',
   'The old Fritz walked on the spot under a ceiling that filled the top third of the frame.', ['C9'], 'E4',
   "Medium close-up of old Fritz, aged 63, in the doorway of the bright room, winter window light on his face, the lock of silver hair on his forehead and the small mole under his left eye clearly visible. In the soft right foreground, the high back of an armchair with someone seated in it.",
   "Old Fritz stops in the doorway, sees the man in the chair and takes one slow step forward.", "Nervous hope; his eyes begin to shine.",
   "His hand leaves the door frame; he straightens his cardigan; a breath catches in his chest.", "Slow pull-back that lets the armchair enter the foreground.", "Dust floats in the window light; tree shadows move faintly on the wall.",
   "Bright neutral winter daylight, clean 1990s colours, no sepia.", "Room tone, one soft footstep on carpet at 32.6 s, music thins to single notes.", 'Cut on his step.')
sc(35.50, 'He still has it', 'found one of those Americans.', 'The payoff: the compass proves who he is before a word is spoken.',
   'The old Ralph was cropped by the right edge and nothing connected him to 1944.', ['C9', 'C10', 'P1'], 'E4',
   "Medium two-shot by the window. Old Ralph sits in the armchair at right, looking up at old Fritz, who is bending toward him from the left. On Ralph's open palm, in the centre of the frame, lies the same worn brass compass with the curved scratch across its lid.",
   "Old Ralph opens his fingers to show the compass; old Fritz sees it and lays his hand over Ralph's hand.", "Ralph's face opens in recognition; Fritz overwhelmed, a trembling smile.",
   "Ralph's aged hand shakes slightly; Fritz lowers himself onto the chair opposite.", "Gentle push-in toward the compass, then a tilt up to both faces.", "Window light glints once on the brass; the blanket shifts on his knees.",
   "Soft daylight from the left, a small warm highlight on the compass.", "Tiny metal click at 34.0 s, a held breath, music box returns with three notes.", 'Straight cut to Ralph.')
sc(39.00, 'Your mother saved my life', 'He said, "Your mother saved my life."', 'Leave the viewer with a face, a compass and a mother.',
   'The old ending had a giant head, a floating bubble, glasses merging with the eyes and captions over the mouth.', ['C10', 'C9', 'P1'], 'E4',
   "Close-up of old Ralph, eyes and chin cleft clearly lit by the window, looking at old Fritz whose shoulder is soft in the left foreground. The joined hands with the compass are at the bottom of the frame.",
   "Old Ralph looks into old Fritz's eyes, his eyes fill, one tear runs down; he tightens his grip on Fritz's hand and nods slowly.", "Gratitude held back for fifty years; a small closed-mouth smile through the tear.",
   "Chin trembles once; shoulders release; his thumb moves over the back of Fritz's hand.", "Very slow push-in on his eyes for three seconds, then a slow tilt down to the compass and hold.", "Dust drifts in the light; the compass needle swings and settles.",
   "Soft window daylight, warming slightly toward the end so that it meets the candle tone of the opening.", "Near silence; last Silent Night phrase ends at 38.1 s; fire crackle fades in under the final half second for the loop.", 'Loop: the warm compass highlight match-cuts to the candle of scene 1.',
   "Close shot of the two old men's joined hands around the open brass compass, warm light on the scratched lid, faces out of frame.", 6)

AUDIT = [  # time shown, seconds for still, heading, finding
 ('0:00 to 0:02', 2.4, 'Opening has no person and no threat', 'A cabin and an empty snowfield for 2.9 seconds. Nothing asks a question, so there is no reason to stay.'),
 ('0:03 to 0:04', 4.4, 'Soldiers pose, they do not hide', 'Squatting with hands on hips, outer faces cropped, identical round eyes that look like spectacles.'),
 ('0:05 to 0:06', 5.6, 'Elisabeth is introduced badly', 'She enters late, stands rigid, and a tree tip appears to grow out of the boy\'s head.'),
 ('0:07 to 0:08', 7.8, 'The knock has no reaction', 'Comic sound arcs around a door. No face shows what the sound means.'),
 ('0:08 to 0:10', 9.6, 'Four Germans march on the spot', 'Rifles float across their bodies, faces turn blue, and a full-frame flash covers the words "Four German".'),
 ('0:10 to 0:12', 12.3, 'Danger is told with a red filter', 'She faces the camera and never acts. The shadows behind her read as antennae.'),
 ('0:13 to 0:14', 13.6, 'Her decision is too small to see', 'Two helmets take the frame while the heroine is a small figure in the distance.'),
 ('0:15 to 0:16', 15.6, 'Lip movement fights the narrator', 'A male narrator speaks over a random female mouth cycle, and her heavy lids look smug.'),
 ('0:16 to 0:18', 17.5, 'Ray burst breaks the tone', 'The moral centre of the story becomes a comic-book pose. Her raised hand is a flat fork.'),
 ('0:18 to 0:21', 19.6, 'Guns are not given up', 'Rifles detach from hands and glide. A finished pile is there from the first frame.'),
 ('0:21 to 0:24', 23.6, 'Seven enemies cannot be counted', 'The camera backs away, two helmets hide the side faces, nobody eats and bare floor fills the bottom.'),
 ('0:24 to 0:27', 24.7, 'Medical scene is cropped and stiff', 'The patient is half out of frame, the leg looks mechanical, pain flips to a grin.'),
 ('0:28 to 0:29', 29.5, 'Handshake has no hands', 'Two black limbs end in one dot, so the key gesture disappears.'),
 ('0:30 to 0:31', 30.5, 'Continuity error: wounded man walks', 'He strolls away unaided. Published accounts describe a stretcher. A white flash then hides the last beat.'),
 ('0:31 to 0:35', 32.5, 'Reunion has no link to 1944', 'About a third of the frame is ceiling, Ralph is cut by the edge, and nothing shows how the men are connected.'),
 ('0:35 to 0:38', 37.5, 'The emotional peak is cluttered', 'Giant head, memory bubble, glasses merging with eyes, caption on the mouth.'),
]
