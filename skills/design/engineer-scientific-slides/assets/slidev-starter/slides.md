---
theme: default
title: Where does a sonic boom come from?
aspectRatio: 16/9
canvasWidth: 980
colorSchema: light
fonts:
  provider: none
  sans: Inter
  mono: IBM Plex Mono
defaults:
  frame: footer
layout: technical-split
frame: none
class: title-example
---

# Where does a sonic boom come from?

Follow the pressure disturbances from an aircraft to the ground.

::visual::

<figure class="technical-figure cover-photo">
  <img src="/figures/x59-first-flight.jpg" alt="NASA X-59 aircraft lifting off, with its long nose pointed to the left">
  <figcaption>NASA X-59 during first takeoff. Photo by NASA / Carla Thomas.</figcaption>
</figure>

<!--
Show the long airframe and ask the audience to keep it in mind. This first-flight image establishes the actual aircraft and its shape. This photo is not evidence of a supersonic run.
-->

---
layout: technical-split
frame: bar
---

# An aircraft makes pressure disturbances as it moves

The wing and fuselage change the pressure in the surrounding air.

What changes when the aircraft outruns those disturbances?

::visual::

<figure class="technical-figure">
  <img src="/figures/pressure-waves.svg" alt="Equal-time diagrams show wavefronts ahead of a subsonic source and an envelope trailing a supersonic source">
  <figcaption>Illustration of a moving point source. Each circle represents one earlier disturbance.</figcaption>
</figure>

<!--
Start with the dots and wavefronts. Each circle expands from the point where the source emitted it. Use the upper row first, then the lower row. Ask students to say what they notice before naming the envelope.
-->

---
layout: technical-split
frame: footer-top-count
---

# Predict where the disturbance reaches an observer

Look at the lower drawing. At this instant, can a point far ahead of the source lie inside one of these wavefronts?

<div v-click class="answer">In this model, it lies ahead of the wavefronts. The envelope trails the moving source.</div>

::visual::

<figure class="technical-figure">
  <img src="/figures/pressure-waves.svg" alt="In the lower drawing, the supersonic source is ahead of the wavefront envelope">
  <figcaption>Same diagram and scale. Focus on the lower row.</figcaption>
</figure>

<!--
Pause before revealing. Have someone point to a wavefront and say what its center represents. This idealized geometry isolates one relationship and leaves out the aircraft shape and propagation through the atmosphere.
-->

---
layout: technical-split
frame: footer
---

# Wind-tunnel images can check a flow prediction

Compare where the shock lines cross the model and the space around it.

The gray image comes from the wind tunnel. The colored field comes from the simulation.

::visual::

<figure class="technical-figure">
  <img src="/figures/x59-schlieren-comparison.jpg" alt="Colored simulated flow overlaid on a grayscale wind-tunnel schlieren image of the X-59 model">
  <figcaption>Cart3D simulation over experimental schlieren. NASA, X-59 talk, slide 16.</figcaption>
</figure>

<!--
Trace a prominent line in the image and ask where it agrees with the simulated feature. Schlieren makes density gradients visible. Treat this comparison as evidence about the flow near the model. The work uses further modeling to predict how the pressure signal reaches the ground.
-->

---
layout: technical-close
frame: count
hidePageNumber: true
---

# Thank you

**Question for discussion**

What could change between the wind tunnel and the ground measurement?

<!--
Return to the difference between near-aircraft flow and what reaches the ground. Ask for one real-world condition, such as atmospheric conditions, and which evidence could measure its effect.
-->

---
frame: footer
---

# References

- NASA, [Advancing NASA Software for Sonic Boom Prediction](https://ntrs.nasa.gov/api/citations/20220017101/downloads/SC22_X59_Presentation_Duensing_v2.pdf?attachment=true), slides 5 and 16.
- NASA, [The Speed of Sound](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/speed-of-sound-interactive/), subsonic and supersonic disturbance propagation.
- NASA / Carla Thomas, [X-59 first-flight photograph](https://commons.wikimedia.org/wiki/File:NASA%E2%80%99s_X-59_Lifts_Off_for_First_Flight_(AFRC2025-0168-014).jpg).

See `sources.md` for the image credit and the distinction between the illustration and observed evidence.
