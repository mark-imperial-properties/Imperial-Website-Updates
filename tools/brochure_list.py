"""The brochure list shared by tools/brochures_pages.py and tools/translate_brochure.py."""

CDN = "https://media.realtyware.net/origins/44840e1891b9509a52c739e68c104369/documents"

# Newest first. "property" is the listing's address in each language (the hreflang links on its page).
BROCHURES = [
    {"ref": "ip2-10918", "property": {
        "en": "/en/IP2-10918-apartment-calvia-mallorca-01A24D",
        "es": "/es/IP2-10918-apartamento-calvia-mallorca-01A24D",
        "de": "/de/IP2-10918-appartement-calvia-mallorca-01A24D",
        "fr": "/fr/IP2-10918-appartement-calvia-mallorca-01A24D",
        "ru": "/ru/IP2-10918-calvia-mallorca-01A24D",
        "sv": "/sv/IP2-10918-lagenhet-calvia-mallorca-01A24D"}},
    {"ref": "ip2-10926", "property": {
        "en": "/en/IP2-10926-villa-calvia-mallorca-01A601",
        "es": "/es/IP2-10926-villa-calvia-mallorca-01A601",
        "de": "/de/IP2-10926-villa-calvia-mallorca-01A601",
        "fr": "/fr/IP2-10926-villa-calvia-mallorca-01A601",
        "ru": "/ru/IP2-10926-kal-viya-calvia-mallorca-01A601",
        "sv": "/sv/IP2-10926-villa-calvia-mallorca-01A601"}},
    {"ref": "ip9-10184", "cover": "brochure-ip9-10184-cover-pool.jpg", "property": {
        "en": "/en/IP9-10184-villa-nova-santa-ponsa-santa-ponsa-001799",
        "es": "/es/IP9-10184-villa-nova-santa-ponsa-santa-ponsa-001799",
        "de": "/de/IP9-10184-villa-nova-santa-ponsa-santa-ponsa-001799",
        "fr": "/fr/IP9-10184-villa-nova-santa-ponsa-santa-ponsa-001799",
        "ru": "/ru/IP9-10184-nova-santa-ponsa-santa-ponsa-calvia-001799",
        "sv": "/sv/IP9-10184-villa-nova-santa-ponsa-santa-ponsa-001799"}},
    {"ref": "ip2-10337", "property": {
        "en": "/en/IP2-10337-villa-port-d-andratx-andratx-006AF2",
        "es": "/es/IP2-10337-villa-puerto-de-andrach-andratx-006AF2",
        "de": "/de/IP2-10337-villa-port-d-andratx-andratx-006AF2",
        "fr": "/fr/IP2-10337-villa-port-d-andratx-andratx-006AF2",
        "ru": "/ru/IP2-10337-port-d-andratx-andratx-mallorca-006AF2",
        "sv": "/sv/IP2-10337-villa-port-d-andratx-andratx-006AF2"}},
    {"ref": "ip2-10322", "property": {
        "en": "/en/IP2-10322-villa-sol-de-mallorca-calvia-006449",
        "es": "/es/IP2-10322-villa-sol-de-mallorca-calvia-006449",
        "de": "/de/IP2-10322-villa-sol-de-mallorca-calvia-006449",
        "fr": "/fr/IP2-10322-villa-sol-de-mallorca-calvia-006449",
        "ru": "/ru/IP2-10322-sol-de-mallorca-calvia-mallorca-006449",
        "sv": "/sv/IP2-10322-villa-sol-de-mallorca-calvia-006449"}},
    {"ref": "ip2-10886", "property": {
        "en": "/en/IP2-10886-apartment-nova-santa-ponsa-santa-ponsa-018C41",
        "es": "/es/IP2-10886-apartamento-nova-santa-ponsa-santa-ponsa-018C41",
        "de": "/de/IP2-10886-appartement-nova-santa-ponsa-santa-ponsa-018C41",
        "fr": "/fr/IP2-10886-appartement-nova-santa-ponsa-santa-ponsa-018C41",
        "ru": "/ru/IP2-10886-nova-santa-ponsa-santa-ponsa-calvia-018C41",
        "sv": "/sv/IP2-10886-lagenhet-nova-santa-ponsa-santa-ponsa-018C41"}},
]


# Languages each brochure has been translated into and published (the brochure is at /brochures/<lang>/<ref>.html).
# A language that is not listed here links to the English brochure.
TRANSLATED = {b["ref"]: ["es", "de", "fr", "ru", "sv"] for b in BROCHURES}


def brochure_href(ref, lang):
    return f"/brochures/{lang}/{ref}.html" if lang in TRANSLATED.get(ref, []) else f"/brochures/{ref}.html"
