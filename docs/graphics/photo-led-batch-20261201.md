# Photo-led reconstruction batch — December 1, 2026

Draft checkpoint preserving the six new actual source sculpts shown to the user. These are NOT approved for merge. Each model was independently authored using observed miniature photographs and hand-interpreted cross sections. Photo camera/pose fitting is approximate, not calibrated; no claimed numeric likeness score. The prior catalog and approved models are untouched on main. Source links and logical paths are preserved; variant models override the entire parts array rather than inheriting incorrect weapon geometry. Jenner retains a digitigrade hock joint. The current art revision bypasses the automatic shape shrinker; no rules changes.

| Candidate | Coarse cells | Fine cells | Standing and walking resampled collision counts |
|---|---:|---:|---|
| hunchback | 4734 | 37902 | 260, 483, 483 |
| catapult | 6078 | 48814 | 268, 441, 441 |
| spider | 2949 | 79304 | 852, 1092, 1092 |
| victor | 4518 | 121053 | 798, 1503, 1503 |
| wolverine | 8735 | 70398 | 440, 760, 760 |
| jenner | 5893 | 46356 | 526, 795, 795 |

Independent Python source raster checks at 1x and authored fine subdivision: zero static overlaps, all occupied parts connected, contiguous backed attachment patches pass. Fine center-ray weapon opening/backing checks pass. These are not Godot screenshots or Godot tests. The approximate articulated audit detects intersections in every candidate; reject production promotion until corrected. Full Godot 4.5 tests and procedural lab alignment still pending, as well as human comparison against prior models and photos. Existing provenance is historical, not newly repeated. No APK or signing edits.

Reference photos:
- hunchback: https://www.rpgminihunter.com.au/cdn/shop/files/Fit_P1190402_Final_1200x1200.jpg?v=1708317528
- catapult: https://www.wargamesemporium.co.uk/cdn/shop/products/catapult_600x.jpg?v=1655981971, https://i.pinimg.com/originals/92/b1/d2/92b1d2acd13ffdd4a745663dd959b42c.jpg
- spider: https://www.rpgminihunter.com.au/cdn/shop/files/Fit_P1190381_Final_1200x1200.jpg?v=1708316651, https://www.rpgminihunter.com.au/cdn/shop/files/Fit_P1190382_Final_1200x1200.jpg?v=1708316652
- victor: https://i.ebayimg.com/images/g/8icAAOSw8DJidYS0/s-l1200.jpg, https://www.rpgminihunter.com.au/cdn/shop/files/Fit_P1190412_Final_1200x1200.jpg?v=1708318015, https://i.ebayimg.com/images/g/HtQAAOSwlPpidYS1/s-l960.png
- wolverine: https://store.catalystgamelabs.com/cdn/shop/files/Wolverine3.png?v=1746551300&width=1445, https://store.catalystgamelabs.com/cdn/shop/files/Wolverine2.png?v=1742579659&width=1445
- jenner: https://www.rpgminihunter.com.au/cdn/shop/files/Fit_P1190416_Final_1200x1200.jpg?v=1708318633, https://i.ebayimg.com/images/g/dHUAAOSwaWRidYD4/s-l500.png
