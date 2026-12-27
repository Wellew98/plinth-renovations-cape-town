"""Photography used on the site, named for search and described accurately.

These are NOT documented Plinth jobs. They are photographs Wellington downloaded
in 2025 while building the previous site; their provenance and licence are not
recorded. They are retained because he uses them and asked that relevance matter
more than origin, but nothing on the site should claim they are Plinth's own work.

Licensed, subject-matched photography lives in library.py and is used for the
service galleries.

The filenames carry the service and the city, because that is what a Cape Town
search looks like; the alts say what is visible in the frame.
"""

HERO = {
    "src": "IMG-20260903-WA0034.jpg",
    "file": "renovated-home-exterior-cape-town.jpg",
    "alt": "White plastered house with a pitched roof and a paved driveway",
    "caption": "White plastered house, paved driveway",
}

PHOTOS = [
    {
        "src": "IMG-20260903-WA0033.jpg",
        "file": "kitchen-renovation-cape-town.jpg",
        "alt": "Finished kitchen with a stone island, timber cabinetry and pendant lights",
        "caption": "Kitchen: stone island, timber joinery",
        "service": "kitchen-renovations",
    },
    {
        "src": "svc-bathroom.jpg",
        "file": "bathroom-renovation-cape-town.jpg",
        "alt": "Completed bathroom with a walk-in shower, floating vanity and full-height tiling",
        "caption": "Bathroom: walk-in shower, floating vanity",
        "service": "bathroom-renovations",
    },
    {
        "src": "IMG-20260903-WA0028.jpg",
        "file": "glass-roof-patio-extension-cape-town.jpg",
        "alt": "Timber frame over a paved courtyard, with two men looking on",
        "caption": "Timber patio frame going up",
        "service": "home-extensions",
    },
    {
        "src": "IMG-20260902-WA0018.jpg",
        "file": "interior-renovation-in-progress-cape-town.jpg",
        "alt": "Three workers in a large hall with tall lit wall recesses, one on a ladder",
        "caption": "Large hall, wall recesses being finished",
        "service": "home-renovations",
    },
    {
        "src": "IMG-20260902-WA0022.jpg",
        "file": "plasterboard-bulkhead-ceiling-cape-town.jpg",
        "alt": "New plasterboard bulkhead meeting an off-shutter concrete wall before skimming",
        "caption": "Bulkhead meeting concrete, before skim",
        "service": "plastering",
    },
    {
        # Confirmed as the team's own photo on 2026-12-27. The strip with a printed
        # name and phone number is cropped off.
        "src": "IMG-20260902-WA0015.jpg",
        "file": "curved-ceiling-led-strip.jpg",
        "alt": "Passage ceiling with a curved bulkhead, downlights and a red LED strip",
        "caption": "Curved passage ceiling with LED strip",
        "crop": (0, 0, 1, 0.92),
        "service": "plastering",
    },
    {
        "src": "IMG-20260902-WA0013.jpg",
        "file": "feature-ceiling-being-built.jpg",
        "alt": "Room with a stepped feature ceiling being built, a worker on a ladder and materials on the floor",
        "caption": "Feature ceiling being built",
        "service": "painting",
    },
    {
        "src": "IMG-20260902-WA0005.jpg",
        "file": "covered-patio-under-construction.jpg",
        "alt": "Covered concrete patio on a building site, with new ceiling boards overhead",
        "caption": "Covered patio, ceiling boards up",
        "service": "home-extensions",
    },
    {
        "src": "IMG-20260902-WA0004.jpg",
        "file": "plaster-ceiling-bulkheads-cape-town.jpg",
        "alt": "Coffered plaster ceiling under construction, with the crew working on the bulkheads",
        "caption": "Coffered ceiling, bulkheads being built",
        "service": "plastering",
    },
    {
        "src": "IMG-20260902-WA0010.jpg",
        "file": "ceiling-grid-under-concrete-slab.jpg",
        "alt": "Metal and timber ceiling grid fixed under a concrete slab",
        "caption": "Ceiling grid under a concrete slab",
        "service": "waterproofing",
    },
    {
        "src": "IMG-20260902-WA0011.jpg",
        "file": "stepped-ceiling-before-paint.jpg",
        "alt": "Room with a stepped feature ceiling before painting, with a worker at the window",
        "caption": "Stepped ceiling before paint",
        "service": "plastering",
    },
    {
        "src": "IMG-20260902-WA0014.jpg",
        "file": "ceiling-grid-before-boards.jpg",
        "alt": "New metal ceiling grid under a concrete slab before the boards go on",
        "caption": "Ceiling grid before the boards go on",
        "service": "waterproofing",
    },
    {
        "src": "IMG-20260902-WA0016.jpg",
        "file": "recessed-ceiling-led-lighting-cape-town.jpg",
        "alt": "Finished feature ceiling with LED strips, downlights and a ring light",
        "caption": "Feature ceiling with LED strips",
        "service": "painting",
    },
    {
        "src": "IMG-20260902-WA0017.jpg",
        "file": "commercial-ceiling-coffers-cape-town.jpg",
        "alt": "Commercial hall with blue coffered ceiling panels and white bulkheads",
        "caption": "Commercial coffered ceiling",
        "service": "painting",
    },
    {
        "src": "IMG-20260902-WA0019.jpg",
        "file": "glass-corridor-ceiling-cape-town.jpg",
        "alt": "Long corridor with lit ceiling recesses and a glass wall",
        "caption": "Corridor ceiling, close to finished",
        "crop": (0, 0, 1, 0.92),
        "service": "painting",
    },
    {
        "src": "IMG-20260902-WA0021.jpg",
        "file": "corridor-ceiling-lighting-cape-town.jpg",
        "alt": "Large corridor with lit ceiling recesses, a glass wall and two workers in hard hats",
        "caption": "Corridor ceiling, work in progress",
        "service": "painting",
    },
    # IMG-20260902-WA0007.jpg left out: a phone screenshot of the WA0021 corridor photo above.
    {
        "src": "IMG-20260902-WA0012.jpg",
        "file": "kitchen-stepped-ceiling.jpg",
        "alt": "Kitchen with a stepped white ceiling panel, downlights and pendant lights",
        "caption": "Kitchen with a stepped ceiling",
        "crop": (0, 0.115, 1, 0.86),
        "service": "home-renovations",
    },
    {
        "src": "IMG-20260902-WA0006.jpg",
        "file": "boardroom-fitout-cape-town.jpg",
        "alt": "Boardroom with a slatted ceiling feature, a long table and wrapped chairs",
        "caption": "Boardroom before handover",
        "service": "home-renovations",
    },
    {
        "src": "IMG-20260903-WA0030.jpg",
        "file": "kitchen-units-led-strip.jpg",
        "alt": "Long timber kitchen units with LED strips underneath and one drawer front still to fit",
        "caption": "Kitchen units, one drawer front to go",
        "service": "tiling",
    },
    {
        "src": "IMG-20260903-WA0031.jpg",
        "file": "kitchen-timber-ceiling-cape-town.jpg",
        "alt": "Kitchen with a timber ceiling, pendant lights and stone worktops",
        "caption": "Kitchen with timber ceiling",
        "service": "kitchen-renovations",
    },
]


def by_file(name):
    from library import LIBRARY
    for _n, _a in LIBRARY:
        if _n == name:
            return {"file": _n, "alt": _a, "caption": _a}
    for p in [HERO] + PHOTOS + STOCK:
        if p["file"] == name:
            return p
    raise KeyError(name)


# No licensed stock remains. The two stopgap images (a Wikimedia roof membrane
# and a public-domain water-damaged ceiling) were retired on 2026-11-09 and
# replaced with Plinth's own photographs from the original batch.
STOCK = []
