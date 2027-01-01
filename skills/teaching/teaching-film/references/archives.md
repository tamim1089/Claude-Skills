# Where to find footage and pictures

Links were opened by a script on 31 December 2026 and answered, unless marked. "Answered" means the page loads. Descriptions come from the owner's list or the page, and were not all checked. Read the licence on each item.

## First: `find.py`

It asks Wikimedia Commons, Internet Archive (including the Prelinger films), NASA, Openverse (pictures) and Wellcome Collection (medicine) at the same time. Use these by hand when it finds nothing good.

## By subject

| Subject | Place | Note |
| --- | --- | --- |
| Physics | [Konstanz physics videos](https://www.campus.uni-konstanz.de/en/physics-in-video-watch-standing-waves-and-jumping-rings) | about 200 real experiments, listed as CC BY-SA 4.0 |
| Physics | [Caltech demonstrations](https://physicsdemos.caltech.edu/) | over 270 demonstrations. Check reuse terms |
| Science and engineering | [TIB AV-Portal](https://av.tib.eu/) | research films and lectures, licence shown for each |
| Mathematics | [Mathematical models archive](https://mathematical-models.org/) | photographs of physical models. Did not answer on 31 December |
| Biology | [iBiology](https://www.ibiology.org/) | scientists explaining their own work |
| Cells | [Cell Image Library](http://www.cellimagelibrary.org/) | microscope pictures and films, licence for each |
| Brain | [Brain Image Library](https://www.brainimagelibrary.org/) | research data in very large files |
| Lab technique | [JoVE](https://www.jove.com/science-education-library/2) | partly paid. Good for learning what to film, not for reuse |
| Networks | [Network Repository](https://networkrepository.com/) | real network data to draw from |
| Wildlife | [Wild Album](https://album.wildlabs.net/) | camera-trap records |
| Islamic architecture | [Archnet, through MIT](https://libraries.mit.edu/akdc/archnet/) | over 120,000 images. Check reuse terms |
| Archaeology, Middle East | [Manar al-Athar, Oxford](https://manar.arch.ox.ac.uk/welcome.html) | over 92,000 photographs, Arabic and English labels |
| Industrial and school films | [Prelinger Archives](https://www.panix.com/~footage/) | many free to reuse, stated film by film |
| Security | your own lab, with `video-maker` `kit/screen.py` | film the real tool. Stock footage of hackers teaches nothing |

## Directories made by librarians

- [CU Boulder image sources](https://www.colorado.edu/artandarthistory/external-image-sources)
- [ACRL digital images guide](https://acrl.libguides.com/irig/digitalimagescollectionsguide): about 950 collections, listed in 2013, so expect dead links
- [Penn, Middle Eastern visual sources](https://guides.library.upenn.edu/c.php?g=846539&p=6099664)
- [McGill, Islamic visual arts](https://libraryguides.mcgill.ca/c.php?g=748132&p=5439167)

## People you can hire

For footage that was never put online, and usually for money: [FOCAL International members](https://focalint.org/members-directory), [Footage.net researchers](https://www.footage.net/archive-producers-and-researchers), [The Archive Project](https://thearchiveproject.com/about-us).

## Clips already checked

Add a row for each clip someone has looked through, so nobody searches for it twice.

| Shows | At | Item | Licence |
| --- | --- | --- | --- |
| an astronaut holding a green ball of liquid on the end of a tool (it is NOT floating free), under a title | 10 s, about one second | [NASA, STEMonstration: Five Senses](https://images.nasa.gov/details/jsc2021m000207-STEMonstrations_Five_Senses_social) | NASA media rules, credit NASA |
| a free-floating ball of water with the astronaut seen through it, under a pH chart | same film, 11 to 12 s | same | same |
| a Falcon 9 booster lands in daylight, one shot with no cut: engines light at 29.4 s, legs open at 41 s, on the ground at 45.4 s | `footage/falcon9-crew9/pad-landing.mp4` (cut from 14:44 of the original) | [NASA, Crew-9 Isolated Launch and Landing Views](https://images.nasa.gov/) | NASA media rules, credit NASA, no hint that NASA endorses us. A commentator talks over the sound, so use the picture only. The cameras on the rocket itself are left out, because they are probably SpaceX's |
| the same landing from the air, 12 to 40 s | `footage/falcon9-crew9/air-landing.mp4` | same | same |
| a car closes in on a digger and stops, daylight, from the driver's view, 5 to 16 s | `footage/dash-rav4/gap.mp4` | [Beers Historic Drives, 9 September 2026](https://archive.org/details/beers-historic-drives-2026-09-09) | CC BY 4.0, name Robert Lee Beers III in the caption. The whole library has 28,344 clips with measured speed, and `Safety Events.csv` lists every hard braking |

When a page of a film is found, its own spoken commentary is a source too: run speech recognition on it. NASA's commentator said the landing burn lights three engines, which corrected our script.
