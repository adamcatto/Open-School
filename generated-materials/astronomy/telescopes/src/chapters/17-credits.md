---
id: credits
n: -
part: Reference
title: Data, credits and further reading
lede: The real data in this booklet are public. Here is where they came from and where to go next.
---

## Observations used

- **M51** ({@fig:twogains}, {@fig:ripples}, {@fig:hubble}, {@fig:stack}, {@fig:m51bands}). X-ray: Chandra X-ray Observatory, observation 13814, NASA/CXC. Ultraviolet: GALEX, NASA/JPL-Caltech. Visible and near infrared: Pan-STARRS1 Surveys, Institute for Astronomy, University of Hawaii, and partners. Infrared: WISE, NASA/JPL-Caltech/UCLA. Except in {@fig:m51bands} the galaxy serves as a test image: the blur, noise or flaw shown is simulated.
- **A star seen by JWST** ({@fig:jwst}). NIRCam images of 2MASS J18022716+6043356 from programme 1536, taken on 8 July 2022. NASA, ESA, CSA, STScI, from the MAST archive.
- **M87\*** ({@ch:m87}). Event Horizon Telescope Collaboration, *First M87 EHT Results: Calibrated Data*, release 2019-D01-01, 11 April 2017, low band, distributed under the Public Domain Dedication and License. The image, and any errors in it, are this booklet's and not the Collaboration's.
- **Positions and brightness of the stars of the Plough** ({@fig:image}). "List of stars in Ursa Major", Wikipedia.

Numbers from other sources in {@ch:rays}: refractive indices, *College Physics 2e*, OpenStax. What students expect of a half-covered lens: M. Risch, "Investigations about Science Misconceptions", 2010, table IX. The size of Newton's first mirror: "Newton's reflector", Wikipedia.

Every other picture, including the star fields, spectra, turbulence and planets, is computed. The programs are in `src/code` and `src/figures`.

## Sources for facts in the eleventh chapter

- Infrared Processing and Analysis Center, [Herschel discovers infrared light](https://www.ipac.caltech.edu/Outreach/Edu/Herschel/herschel_bio.html).
- Chandra X-ray Center, [M51 in X-rays](https://chandra.cfa.harvard.edu/photo/2014/m51/), [the telescope system](https://www.chandra.harvard.edu/about/telescope_system.html) and [the mirrors in the Proposers' Observatory Guide](https://cxc.cfa.harvard.edu/proposer/POG/html/HRMA.html). Sizes, angles, areas and smoothness.
- Green Bank Observatory, [Proposer's guide](https://www.gb.nrao.edu/scienceDocs/GBTpg.pdf). The beam of the 100 m telescope.
- A. A. Penzias, [a look back at the paper of 1965](https://garfield.library.upenn.edu/classics1981/A1981LL57400001.pdf), 1981. The hiss from the sky, and the pigeons.
- [The science performance of JWST](https://arxiv.org/abs/2207.05632) and [How dark the sky: the JWST backgrounds](https://arxiv.org/abs/2211.09890), and NASA, [Webb's sunshield](https://science.nasa.gov/mission/webb/webbs-sunshield).
- Gemini Observatory, [Introduction to mid-infrared observing](https://www.gemini.edu/sciops/instruments/mid-ir-resources/mid-ir-observing). Chopping.
- [Hans Wolter, a pioneer of applied optics](https://arxiv.org/abs/1610.00266).
- [The Burst Alert Telescope on Swift](https://arxiv.org/abs/astro-ph/0507410). A coded mask in use.
- [Fermi Gamma-ray Space Telescope](https://arxiv.org/abs/2210.12875), a review. How its detector works, and its area.
- F. Aharonian and others, [Observations of the Crab Nebula with H.E.S.S.](https://arxiv.org/abs/astro-ph/0607333) The number of gamma rays above 1 TeV. Two reviews of [Cherenkov telescopes](https://arxiv.org/abs/0803.1609) and [their pictures of showers](https://arxiv.org/abs/0812.4198).
- [IceCube quick facts](https://icecube.wisc.edu/about-us/facts), [LIGO facts](https://ligo.caltech.edu/page/facts), and [Multi-messenger observations of a binary neutron star merger](https://arxiv.org/abs/1710.05833).
- The refractive index of gold for X-rays was computed with the Python package `periodictable`.

## Sources for facts in the fifth chapter

- L. Allen and others, [*The Hubble Space Telescope Optical Systems Failure Report*](https://ntrs.nasa.gov/citations/19910003124), NASA, 1990. The null corrector, the rod and its cap, the tests that were put aside, and the size of the error.
- J. R. Fienup and others, [Hubble Space Telescope characterized by using phase-retrieval algorithms](https://doi.org/10.1364/AO.32.001747), 1993. The conic constant from pictures of stars.
- M. Bottema, [Reflective correctors for the Hubble Space Telescope axial instruments](https://www.montana.edu/jshaw/documents/17c%20Hubble_correctors_AO1993.pdf), *Applied Optics*, 1993. The conic constants as planned and as made, and how the small mirrors cancel the flaw.
- NASA, [Hubble's mirror flaw](https://www.nasa.gov/content/hubbles-mirror-flaw), and "Corrective Optics Space Telescope Axial Replacement", Wikipedia. The repair of 1993.
- D. S. Acton and others, [on the alignment of JWST](https://ntrs.nasa.gov/citations/20230011349), and C.-P. Lajoie and others, [A Year of Wavefront Sensing with JWST in Flight](https://arxiv.org/abs/2307.11179), 2023.

## Papers behind the text

- G. B. Airy, "On the Diffraction of an Object-glass with Circular Aperture", 1835. The image of a star.
- A. N. Kolmogorov, "The local structure of turbulence in incompressible viscous fluid", 1941.
- H. W. Babcock, "The possibility of compensating astronomical seeing", 1953.
- D. L. Fried, "Probability of getting a lucky short-exposure image through turbulence", 1978.
- J. A. Högbom, "Aperture synthesis with a non-regular distribution of interferometer baselines", 1974. CLEAN.
- M. Mayor and D. Queloz, "A Jupiter-mass companion to a solar-type star", 1995.
- Event Horizon Telescope Collaboration, "First M87 Event Horizon Telescope Results", papers I–VI, 2019.
- M. Tsang, R. Nair and X.-M. Lu, "Quantum theory of superresolution for two incoherent optical point sources", 2016.

## Sources for facts in the sixth chapter

- J. Osborn and others, [Optical turbulence profiling with Stereo-SCIDAR for VLT and ELT](https://arxiv.org/abs/1806.02585). The measured air above Paranal.
- P. Martinez and others, [Atmospheric image blur with finite outer scale](https://arxiv.org/abs/1003.4593). The largest swirls, and what they do to a large telescope.
- J. E. Baldwin and others, [Diffraction-limited 800 nm imaging with the 2.56 m Nordic Optical Telescope](https://arxiv.org/abs/astro-ph/0101408). Lucky imaging, and Fried's formula.
- N. M. Law and others, [Getting lucky with adaptive optics](https://arxiv.org/abs/0805.1921). Lucky imaging on the 5 m telescope at Palomar.
- F. Patat, [an article on the night sky over Paranal](https://www.eso.org/sci/publications/messenger/archive/no.115-mar04/messenger-no115-18-21.pdf), *The Messenger* 115. The light of the sky itself.
- *Wikipedia*, [Radio window](https://en.wikipedia.org/wiki/Radio_window). Which radio waves reach the ground.

## Sources for facts in the first chapter

- A. MacRobert, [The stellar magnitude system](https://www.skyandtelescope.com/astronomy-resources/the-stellar-magnitude-system), *Sky & Telescope*. The history of magnitudes.
- Museo Galileo, [Galileo's objective lens](https://catalogue.museogalileo.it/object/GalileosObjectiveLens.html). Its width, and its use in 1609 and 1610.
- M. Kalloniatis and C. Luu, [Temporal resolution](https://www.webvision.pitt.edu/book/part-viii-psychophysics-of-vision/temporal-resolution/), *Webvision*. How long the eye adds up light.

## Books to grow into

- *Observational Astrophysics*, P. Léna and others. The whole field at graduate level.
- *Astronomical Optics*, D. J. Schroeder. Telescope design and aberrations.
- *Introduction to Fourier Optics*, J. W. Goodman. The clearest account of {@ch:diffraction}.
- *Adaptive Optics for Astronomical Telescopes*, J. W. Hardy.
- *Interferometry and Synthesis in Radio Astronomy*, A. R. Thompson, J. M. Moran and G. W. Swenson. Free to read online.
- *Essential Radio Astronomy*, J. J. Condon and S. M. Ransom. Also free online.

## Sources for facts in the third chapter

- *Wikipedia*: [Achromatic lens](https://en.wikipedia.org/wiki/Achromatic_lens), [Speculum metal](https://en.wikipedia.org/wiki/Speculum_metal), [Silvering](https://en.wikipedia.org/wiki/Silvering), [Yerkes Observatory](https://en.wikipedia.org/wiki/Yerkes_Observatory), [BTA-6](https://en.wikipedia.org/wiki/BTA-6). History of lenses, mirrors and mounts.
- Royal Society, [Hevelius's telescope](https://pictures.royalsociety.org/image-rs-17695), a picture of 1673.
- COMSOL, [Hubble Space Telescope](https://doc.comsol.com/6.1/doc/com.comsol.help.models.roptics.hubble_space_telescope/models.roptics.hubble_space_telescope.pdf). The shapes and positions of Hubble's mirrors.
- Schott, [Zerodur](https://www.schott.com/en-gb/products/zerodur/technical-details). Stiffness, density and conduction of heat.
- European Southern Observatory, [The VLT primary mirrors](https://eso.org/sci/facilities/paranal/telescopes/ut/m1unit.html) and [the ELT's first light](https://www.eso.org/public/announcements/ann25001/).
- Lawrence Berkeley Laboratory, [Keck telescope](https://www2.lbl.gov/Science-Articles/Archive/keck-telescope.html), 1992. Segments, sensors and motors.
- Rubin Observatory, [Two mirrors in one](https://rubinobservatory.org/news/2-mirrors-in-one). The turning furnace.
- University of Michigan, [Star data for a course](https://public.websites.umich.edu/~sarhaus/courses/NRE530_F1998/almc/data.html). Positions of the stars in {@fig:skyturn}.

## How this booklet was made

An AI assistant wrote the text, figures and programs at the direction of Adam Catto. The programs were run, and the output you see is what they printed. No specialist has reviewed the whole text yet. Facts about telescopes being built are as of December 2026. If you find a mistake, please report it in the project's repository.

You may copy, change and share the text and figures if you give credit (Creative Commons Attribution 4.0), and use the programs freely (MIT licence). The observations listed above remain under the terms of their archives.
