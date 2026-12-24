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

## Sources for facts in the twelfth chapter

- A. A. Michelson and F. G. Pease, [Measurement of the diameter of α Orionis with the interferometer](https://adsabs.harvard.edu/pdf/1921ApJ....53..249M), 1921. The date, the 121 inches, the wavelength, and the other stars used as a check.
- *Universe Magazine*, [How stellar sizes are measured](https://universemagazine.com/en/how-stellar-sizes-are-measured-starting-with-betelgeuse/). Later sizes of Betelgeuse.
- J. D. Monnier and R. J. Allen, [Radio and optical interferometry](https://arxiv.org/abs/1201.2963), 2012. Noise of amplifiers, how long a phase keeps, delay lines, closure phases, and where CLEAN fails.
- National Radio Astronomy Observatory, [Resolution of the VLA](https://science.nrao.edu/facilities/vla/docs/manuals/oss2017A/performance/resolution) and [Astronomical shapeshifter](https://public.nrao.edu/news/the-very-large-array-astronomical-shapeshifter/). Its baselines, and its dishes on rails.
- Nobel Foundation, [Press release of 1974](https://www.nobelprize.org/prizes/physics/1974/press-release/). Martin Ryle.
- *Wikipedia*, [Closure phase](https://en.wikipedia.org/wiki/Closure_phase) and [Roger Clifton Jennison](https://en.wikipedia.org/wiki/Roger_Clifton_Jennison).
- Y. Wiaux and others, [Compressed sensing imaging techniques for radio interferometry](https://arxiv.org/abs/0812.4933). CLEAN as matching pursuit.
- [CHARA array delay lines](https://arxiv.org/abs/2602.16009), 2026. The carts and how exactly they run.
- GRAVITY Collaboration, [Detection of the Schwarzschild precession in the orbit of the star S2](https://arxiv.org/abs/2004.07187), 2020.

## Papers behind the text

- G. B. Airy, "On the Diffraction of an Object-glass with Circular Aperture", 1835. The image of a star.
- A. N. Kolmogorov, "The local structure of turbulence in incompressible viscous fluid", 1941.
- H. W. Babcock, "The possibility of compensating astronomical seeing", 1953.
- D. L. Fried, "Probability of getting a lucky short-exposure image through turbulence", 1978.
- J. A. Högbom, "Aperture synthesis with a non-regular distribution of interferometer baselines", 1974. CLEAN.
- M. Mayor and D. Queloz, "A Jupiter-mass companion to a solar-type star", 1995.
- Event Horizon Telescope Collaboration, "First M87 Event Horizon Telescope Results", papers I–VI, 2019.
- M. Tsang, R. Nair and X.-M. Lu, "Quantum theory of superresolution for two incoherent optical point sources", 2016.

## Sources for facts in the thirteenth chapter

- Event Horizon Telescope Collaboration, First M87 Results: [I. The shadow](https://arxiv.org/abs/1906.11238), [II. Array and instrumentation](https://arxiv.org/abs/1906.11239), [III. Data processing and calibration](https://arxiv.org/abs/1906.11240), [IV. Imaging](https://arxiv.org/abs/1906.11241) and [VI. Shadow and mass](https://arxiv.org/abs/1906.11243), 2019. The two masses, the places of the telescopes, the recording, the clocks, the four teams, the tests with invented skies, and the published ring.
- Event Horizon Telescope Collaboration, [First Sagittarius A* results, I](https://arxiv.org/abs/2311.08680), 2022.
- Event Horizon Telescope Collaboration, [The persistent shadow of the supermassive black hole of M 87, I](https://experts.arizona.edu/en/publications/the-persistent-shadow-of-the-supermassive-black-hole-of-m-87-i-ob/), 2024. The ring in 2018.
- C. L. Carilli and N. Thyagarajan, [Hybrid mapping of the black hole shadow in M87](https://arxiv.org/abs/2111.11626), 2021. A check from outside.
- M. Miyoshi, Y. Kato and J. Makino, [The jet and resolved features of the central supermassive black hole of M 87](https://arxiv.org/abs/2205.04623), 2022, and their [reply to the Collaboration](https://arxiv.org/abs/2207.13279), which quotes its comments. The view that the ring is an artefact.

## Sources for facts in the sixth chapter

- J. Osborn and others, [Optical turbulence profiling with Stereo-SCIDAR for VLT and ELT](https://arxiv.org/abs/1806.02585). The measured air above Paranal.
- P. Martinez and others, [Atmospheric image blur with finite outer scale](https://arxiv.org/abs/1003.4593). The largest swirls, and what they do to a large telescope.
- J. E. Baldwin and others, [Diffraction-limited 800 nm imaging with the 2.56 m Nordic Optical Telescope](https://arxiv.org/abs/astro-ph/0101408). Lucky imaging, and Fried's formula.
- N. M. Law and others, [Getting lucky with adaptive optics](https://arxiv.org/abs/0805.1921). Lucky imaging on the 5 m telescope at Palomar.
- F. Patat, [an article on the night sky over Paranal](https://www.eso.org/sci/publications/messenger/archive/no.115-mar04/messenger-no115-18-21.pdf), *The Messenger* 115. The light of the sky itself.
- *Wikipedia*, [Radio window](https://en.wikipedia.org/wiki/Radio_window). Which radio waves reach the ground.

## Sources for facts in the seventh chapter

- H. W. Babcock, the [paper of 1953](https://iopscience.iop.org/article/10.1086/126606) listed above. The oil film, its speed and the star it needs.
- R. Davies and M. Kasper, [Adaptive Optics for Astronomy](https://arxiv.org/abs/1201.5741), 2012. The first systems, and the kinds of adaptive optics.
- ESO, [press release of 26 October 1989](https://www.eso.org/public/news/eso8908), and [the ELT's fourth mirror](https://elt.eso.org/mirror/M4/) and [timeline](https://elt.eso.org/about/timeline/).
- W. M. Keck Observatory, [Laser guide star adaptive optics: basics](https://www2.keck.hawaii.edu/optics/lgsao/lgsbasics.html). Which stars are bright and close enough, and the sodium layer.
- C. Max, *Adaptive Optics*, lecture 7, University of California, Santa Cruz, 2020. The sizes of the errors.
- O. Guyon, [Adaptive optics](https://subarutelescope.org/staff/guyon/15teaching.web/00AstrOptics.web/AstrOpt_16adaptiveoptics.pdf), lecture notes. Why a laser star cannot show a lean of the whole wave.
- [Infrared adaptive optics reveals stars orbiting within light-hours of the Milky Way's center](https://physicstoday.aip.org/news/infrared-adaptive-optics-reveals-stars-orbiting-within-light-hours-of-the-milky-ways-center), *Physics Today*, 2003; GRAVITY Collaboration, [on the orbit of S2](https://arxiv.org/abs/1807.09409), 2018; and the [Nobel Prize in Physics 2020](https://www.nobelprize.org/prizes/physics/2020/press-release/).

## Sources for facts in the first chapter

- A. MacRobert, [The stellar magnitude system](https://www.skyandtelescope.com/astronomy-resources/the-stellar-magnitude-system), *Sky & Telescope*. The history of magnitudes.
- Museo Galileo, [Galileo's objective lens](https://catalogue.museogalileo.it/object/GalileosObjectiveLens.html). Its width, and its use in 1609 and 1610.
- M. Kalloniatis and C. Luu, [Temporal resolution](https://www.webvision.pitt.edu/book/part-viii-psychophysics-of-vision/temporal-resolution/), *Webvision*. How long the eye adds up light.

## Sources for facts in the eighth chapter

- G. Manasseh and others, [Retinal and post-retinal contributions to the quantum efficiency of the human eye](https://arxiv.org/abs/1208.1652). How many photons count towards seeing.
- W. Keel, [Astronomical Photography](https://pages.astronomy.ua.edu/keel/techniques/photo.html), University of Alabama. What a photographic plate records.
- [Characterization of the CSST Survey Camera CCDs](https://arxiv.org/abs/2609.19105). Measured efficiency, charge transfer and differences between pixels.
- Teledyne e2v, data sheets of the [CCD231-C6](https://www.oir.caltech.edu/twiki_oir/pub/Palomar/WaSP/ScienceCcds/ccd231-C6_V2_Nov2014.pdf) and [CCD44-82](https://www.ing.iac.es/~eng/detectors/SDSU/hardware/Red+/CCD44-82datasheet.pdf). Dark current and how it depends on temperature, full wells, read noise.
- D. Groom, [Cosmic rays and other nonsense in astronomical CCD imagers](https://www.astronomy.ohio-state.edu/MDM/OSMOS/CCD_CosmicRays_groom.pdf), and ESO, [EEV44-82 CCDs](https://eso.org/sci/facilities/develop/detectors/optdet/docs/reports/EEV-report.html). Particle hits.
- J. Morrison and others, [JWST MIRI flight performance: Detector Effects and Data Reduction Algorithms](https://arxiv.org/abs/2308.16327). Infrared chips that are read without being emptied.
- S. Tulloch and V. Dhillon, [On the use of electron-multiplying CCDs for astronomical spectroscopy](https://arxiv.org/abs/1009.3403).
- B. A. Mazin and others, [ARCONS](https://arxiv.org/abs/1007.0752). A superconducting camera.
- NOIRLab, [50 years of CCDs](https://noirlab.edu/public/blog/50-years-ccds), and [Large-format imaging systems based on solid-state detectors in optical astronomy](https://arxiv.org/abs/2412.10833). The early history.

## Books to grow into

- *Observational Astrophysics*, P. Léna and others. The whole field at graduate level.
- *Astronomical Optics*, D. J. Schroeder. Telescope design and aberrations.
- *Introduction to Fourier Optics*, J. W. Goodman. The clearest account of {@ch:diffraction}.
- *Adaptive Optics for Astronomical Telescopes*, J. W. Hardy.
- *Interferometry and Synthesis in Radio Astronomy*, A. R. Thompson, J. M. Moran and G. W. Swenson. Free to read online.
- *Essential Radio Astronomy*, J. J. Condon and S. M. Ransom. Also free online.

## Sources for facts in the tenth chapter

- American Institute of Physics, [Auguste Comte](https://history.aip.org/exhibits/cosmology/tools/tools-comte.htm). His words on the stars.
- *Chemistry World*, [Kirchhoff's spectroscope](https://www.chemistryworld.com/opinion/kirchhoffs-spectroscope/6547.article). Fraunhofer's lines and the salted flame.
- American Physical Society, [Discovery of helium](https://www.aps.org/publications/apsnews/201409/physicshistory.cfm), and *Physics Today*, [Helium discovered](https://physicstoday.aip.org/news/helium-discovered).
- American Museum of Natural History, [Cecilia Payne and the composition of the stars](https://www.amnh.org/learn-teach/curriculum-collections/cosmic-horizons-book/cecilia-payne-profile).
- M. Asplund and others, [The chemical make-up of the Sun](https://arxiv.org/abs/2105.01661). Hydrogen and calcium.
- L. Ivanjek and others, [Probing student understanding of spectra](https://par.nsf.gov/servlets/purl/10325850). Many students think that the slit or the grating makes the lines.
- F. Pepe and others, [ESPRESSO at VLT](https://arxiv.org/abs/2010.00316). Its grating, its slicer and its precision.
- European Southern Observatory, [HARPS](https://www.hq.eso.org/sci/facilities/lasilla/instruments/harps/science/papers/6269-25.pdf) and [MUSE](https://eso.org/sci/facilities/paranal/instruments/muse/inst.html).
- DESI Collaboration, [Overview of the instrumentation](https://arxiv.org/abs/2205.10939), and *Wikipedia*, [DESI](https://en.wikipedia.org/wiki/Dark_Energy_Spectroscopic_Instrument). The number of galaxies.
- NASA Exoplanet Archive, [51 Peg](https://exoplanetarchive.ipac.caltech.edu/overview/51%20Peg). Its wobble and mass.
- [The magnetically quiet solar surface dominates HARPS-N solar RVs](https://arxiv.org/abs/2311.16076). How much the Sun's own surface shifts its lines.

## Sources for facts in the third chapter

- *Wikipedia*: [Achromatic lens](https://en.wikipedia.org/wiki/Achromatic_lens), [Speculum metal](https://en.wikipedia.org/wiki/Speculum_metal), [Silvering](https://en.wikipedia.org/wiki/Silvering), [Yerkes Observatory](https://en.wikipedia.org/wiki/Yerkes_Observatory), [BTA-6](https://en.wikipedia.org/wiki/BTA-6). History of lenses, mirrors and mounts.
- Royal Society, [Hevelius's telescope](https://pictures.royalsociety.org/image-rs-17695), a picture of 1673.
- COMSOL, [Hubble Space Telescope](https://doc.comsol.com/6.1/doc/com.comsol.help.models.roptics.hubble_space_telescope/models.roptics.hubble_space_telescope.pdf). The shapes and positions of Hubble's mirrors.
- Schott, [Zerodur](https://www.schott.com/en-gb/products/zerodur/technical-details). Stiffness, density and conduction of heat.
- European Southern Observatory, [The VLT primary mirrors](https://eso.org/sci/facilities/paranal/telescopes/ut/m1unit.html) and [the ELT's first light](https://www.eso.org/public/announcements/ann25001/).
- Lawrence Berkeley Laboratory, [Keck telescope](https://www2.lbl.gov/Science-Articles/Archive/keck-telescope.html), 1992. Segments, sensors and motors.
- Rubin Observatory, [Two mirrors in one](https://rubinobservatory.org/news/2-mirrors-in-one). The turning furnace.
- University of Michigan, [Star data for a course](https://public.websites.umich.edu/~sarhaus/courses/NRE530_F1998/almc/data.html). Positions of the stars in {@fig:skyturn}.

## Sources for facts in the ninth chapter

- Ž. Ivezić and others, [LSST: from science drivers to reference design](https://arxiv.org/abs/0805.2366). Rubin's mirror, field, exposure times, passes and depths.
- Rubin Observatory, [the survey begins](https://rubinobservatory.org/news/action-rubin-lsst-begins), 30 June 2026.
- L. Lindegren and others, [Gaia Early Data Release 3: the astrometric solution](https://arxiv.org/abs/2012.03380). The number of stars and the errors of their positions.
- Canadian Astronomy Data Centre, [Digitized Sky Survey](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/dss). How faint the Palomar plates of the 1950s go.
- Starlink Project, [optimal photometry](https://starlink.eao.hawaii.edu/docs/sun45.htx/sun45se13.html). The gain from weighting pixels in place of drawing a circle, "around 10 per cent".

## How this booklet was made

An AI assistant wrote the text, figures and programs at the direction of Adam Catto. The programs were run, and the output you see is what they printed. No specialist has reviewed the whole text yet. Facts about telescopes being built are as of December 2026. If you find a mistake, please report it in the project's repository.

## Sources for facts in the fifteenth chapter

- M. Tsang, R. Nair and X.-M. Lu, [Quantum theory of superresolution](https://arxiv.org/abs/1511.00552), 2016. Rayleigh's curse, the quantum limit, and why the centre must be known.
- W. K. Tham, H. Ferretti and A. M. Steinberg, [Beating Rayleigh's curse by imaging using phase information](https://arxiv.org/abs/1606.02666), 2016. The experiment in Toronto.
- Y. J. Kim and others, [On-sky demonstration of subdiffraction-limited astronomical measurement using a photonic lantern](https://arxiv.org/abs/2510.19911), 2025. The shape sorter at the Subaru telescope.
- C. Reylé and others, [The 10 parsec sample in the Gaia era](https://arxiv.org/abs/2104.14972), 2021. The number of stars of each type.
- C. C. Stark and others, [Paths to robust exoplanet science yield margin for the Habitable Worlds Observatory](https://arxiv.org/abs/2405.19418), 2024. The share of 24%, the goal of 25 planets, two years of observing and the noise of the detector.
- T. D. Brandt and D. S. Spiegel, [Prospects for detecting oxygen, water, and chlorophyll on an exo-Earth](https://arxiv.org/abs/1404.5337), 2014. The resolving power for oxygen and water.
- G. T. van Belle, A. B. Meinel and M. P. Meinel, [The scaling relationship between telescope cost and aperture size](https://arxiv.org/abs/2107.09605), 2004. The powers of 2.8 and 2.5. Gemini Observatory, [Media facts](https://webarchive.gemini.edu/media/mediafacts.html). European Southern Observatory, [Facts about the ELT](https://elt.eso.org/about/facts/).
- European Space Agency, [Webb and Ariane 5: a fit made perfect](https://www.esa.int/ESA_Multimedia/Images/2021/06/Webb_and_Ariane_5_a_fit_made_perfect) and [LISA factsheet](https://www.esa.int/Science_Exploration/Space_Science/LISA_factsheet).
- Fermilab, [Rubin begins its survey](https://news.fnal.gov/2026/06/action-nsf-doe-vera-c-rubin-observatory-begins-capturing-the-greatest-cosmic-movie-ever-made/), 2026. Spaceflight Now, [First images from Roman](https://spaceflightnow.com/2026/12/07/first-images-from-nasas-roman-telescope-capture-unprecedented-detail-of-the-cosmos/), 2026. *Wikipedia*, [Square Kilometre Array](https://en.wikipedia.org/wiki/Square_Kilometre_Array) and [Habitable Worlds Observatory](https://en.wikipedia.org/wiki/Habitable_Worlds_Observatory).
- [The exploration of the unknown](https://www8.nationalacademies.org/astro2010/DetailFileDisplay.aspx?id=94), and *Wikipedia*, [History of gamma-ray burst research](https://en.wikipedia.org/wiki/History_of_gamma-ray_burst_research). Discoveries that nobody had planned.

## Copying and sharing

You may copy, change and share the text and figures if you give credit (Creative Commons Attribution 4.0), and use the programs freely (MIT licence). The observations listed above remain under the terms of their archives.

## Sources for facts in the fourteenth chapter

- NASA Exoplanet Archive, [front page](https://exoplanetarchive.ipac.caltech.edu/). The number of known planets, 6,488 on 17 December 2026.
- T. Currie and others, [Direct imaging and spectroscopy of extrasolar planets](https://arxiv.org/abs/2205.05696), 2022. How many have been seen, contrasts of Earth and Jupiter in visible and infrared light, and planets that were not planets.
- B. Lyot, [A study of the solar corona and prominences without eclipses](https://adsabs.harvard.edu/pdf/1939MNRAS..99..580L), 1939, and High Altitude Observatory, [Bernard Lyot](https://www2.hao.ucar.edu/education/scientists/bernard-lyot-1897-1952).
- C. Marois and others, [Direct imaging of multiple planets orbiting the star HR 8799](https://arxiv.org/abs/0811.2606), 2008. Angles, brightness and temperatures of the planets. R. Soummer and others, [on the pictures of 1998](https://arxiv.org/abs/1110.1382), 2011.
- C. Marois and others, [Angular differential imaging](https://arxiv.org/abs/astro-ph/0512335), 2006.
- M. Langlois and others, [The SPHERE infrared survey for exoplanets, II](https://arxiv.org/abs/2103.03976), 2021. What an 8 m telescope on the ground reaches.
- I. Snellen and others, [The fast spin-rotation of a young extrasolar planet](https://arxiv.org/abs/1404.7506), 2014. β Pictoris b.
- B.-J. Seo and others, [Testbed demonstration of high-contrast coronagraph imaging](https://authors.library.caltech.edu/records/rftvd-fv866), 2019.
- HabEx team, [Final report](https://arxiv.org/abs/2001.06683), 2019. The starshade.
- NASA, [Roman coronagraph achieves key goal](https://science.nasa.gov/blogs/roman/2026/12/22/nasas-roman-coronagraph-achieves-key-goal/), 22 December 2026, and Jet Propulsion Laboratory, [The Roman Coronagraph Instrument](https://www.jpl.nasa.gov/missions/the-roman-coronagraph-instrument/).
- NASA, [Technology plan of the Habitable Worlds Observatory](https://ntrs.nasa.gov/api/citations/20260005925/downloads/Tech_Plan2-3.pdf), 2026. Contrast, stability and size.
