# Prompt Templates

## Character + world keyframe (image model, 720x1280)
Vertical 9:16 keyframe for a viral animated story short. Flat 2D stick cartoon characters over a bright stylized 3D miniature diorama background, painterly low-poly toy world, saturated colors, soft shadows, not photorealistic. Background: [PLACE: miniature town/fields/harbor, landmark, trees, puffy white cartoon clouds, blue sky]. Foreground characters, all tiny flat 2D stick figures with huge white round heads, thick black outlines, tiny trapezoid bodies, thin stick arms and legs, simple color-block costumes: [CHARACTER A: color, hat, expression, action]; [CHARACTER B: color, hat, opposite expression, reaction]. Huge scale contrast with [CENTRAL OBJECT]. Funny exaggerated expressions, clear foreground/midground/background. No text, no words, no watermark, no logos.

## Scene keyframe (image model, pass character keyframe as reference)
Same characters and same diorama world as the reference image, identical designs. New scene: [ACTION + REACTION + CENTRAL OBJECT]. Bright saturated low-poly diorama, puffy clouds, soft shadows. Characters small in frame with the world around them. No text, no watermark.

## Animate a keyframe (video model, image-to-video)
Animate this exact keyframe. Keep the flat 2D stick characters identical in design and the bright 3D diorama background consistent. Action: [ONE clear action + one reaction, e.g. "the admiral knocks proudly on the hull and grins; the commander knocks his tiny tank, it dents like a tin can, he sweats"]. Camera: [slow orbit / push-in / crane-up reveal / tracking shot], continuous movement, no hard cuts. Gentle background motion: clouds drift, leaves/water move. Smooth cartoon motion, faces do not morph, characters stay flat 2D against the 3D world. Duration [5-8] seconds, vertical 9:16. No text, no subtitles, no watermark (subtitles are added in editing).

## Negative prompt (where supported)
photorealistic, realistic human proportions, detailed uniform, dark cinematic, horror, gore, morphing face, extra fingers, text, watermark, logo, blurry, static camera
