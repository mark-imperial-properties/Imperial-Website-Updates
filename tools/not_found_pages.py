"""Write the not-found (404) page in every language from one template.

    python3 tools/not_found_pages.py

Writes articles/notFound.<lang>.html. The engine shows the page of the visitor's language
whenever an address does not exist (article type 11, one per language).
"""

# The page's own address, and the addresses it links to, per language
LINKS = {
    "en": {"home": "/en", "buy": "/en/buy", "rent": "/en/rent", "places": "/en/our-favourite-places", "brochures": "/en/brochures", "blog": "/en/blog"},
    "es": {"home": "/es", "buy": "/es/comprar", "rent": "/es/alquilar", "places": "/es/nuestros-lugares-favoritos", "brochures": "/es/folletos", "blog": "/es/blog"},
    "de": {"home": "/de", "buy": "/de/kaufen", "rent": "/de/mieten", "places": "/de/unsere-lieblingsorte", "brochures": "/de/broschueren", "blog": "/de/blog"},
    "fr": {"home": "/fr", "buy": "/fr/acheter", "rent": "/fr/louer", "places": "/fr/nos-lieux-preferes", "brochures": "/fr/brochures", "blog": "/fr/blog"},
    "ru": {"home": "/ru", "buy": "/ru/kupit", "rent": "/ru/arenda", "places": "/ru/nashi-lyubimye-mesta", "brochures": "/ru/broshyury", "blog": "/ru/blog"},
    "sv": {"home": "/sv", "buy": "/sv/kopa", "rent": "/sv/hyra", "places": "/sv/vara-favoritplatser", "brochures": "/sv/broschyrer", "blog": "/sv/blogg"},
}

TEXT = {
    "en": {
        "crumbLabel": "Breadcrumb", "home": "Home", "current": "Page not found",
        "eyebrow": "Error 404", "h1": "Page not found",
        "lede": "The page you were looking for has moved or no longer exists. Our listings change often, so a link to a property may be out of date because it has been sold or let.",
        "refTitle": "Looking for a property?", "refLabel": "Reference number", "refPlaceholder": "e.g. IP2-10886", "refButton": "Find it",
        "linksTitle": "Or carry on from here",
        "links": {"buy": "Properties for sale", "rent": "Properties to rent", "places": "Our favourite places", "brochures": "Property brochures", "blog": "Blog", "contact": "Contact us"},
        "title": "Page not found | Imperial Properties Mallorca",
        "description": "The page you were looking for has moved or no longer exists. Find properties for sale and to rent in South West Mallorca, or contact us.",
    },
    "es": {
        "crumbLabel": "Ruta de navegación", "home": "Inicio", "current": "Página no encontrada",
        "eyebrow": "Error 404", "h1": "Página no encontrada",
        "lede": "La página que busca ha cambiado de dirección o ya no existe. Nuestras propiedades cambian a menudo, así que un enlace a una propiedad puede estar desactualizado porque ya se ha vendido o alquilado.",
        "refTitle": "¿Busca una propiedad?", "refLabel": "Número de referencia", "refPlaceholder": "p. ej. IP2-10886", "refButton": "Buscar",
        "linksTitle": "O continúe desde aquí",
        "links": {"buy": "Propiedades en venta", "rent": "Propiedades en alquiler", "places": "Nuestros lugares favoritos", "brochures": "Folletos de propiedades", "blog": "Blog", "contact": "Contacto"},
        "title": "Página no encontrada | Imperial Properties Mallorca",
        "description": "La página que busca ha cambiado o ya no existe. Encuentre propiedades en venta y en alquiler en el suroeste de Mallorca, o contáctenos.",
    },
    "de": {
        "crumbLabel": "Brotkrümelnavigation", "home": "Startseite", "current": "Seite nicht gefunden",
        "eyebrow": "Fehler 404", "h1": "Seite nicht gefunden",
        "lede": "Die gesuchte Seite ist umgezogen oder existiert nicht mehr. Unser Angebot ändert sich oft, daher kann ein Link zu einer Immobilie veraltet sein, weil sie verkauft oder vermietet wurde.",
        "refTitle": "Sie suchen eine Immobilie?", "refLabel": "Referenznummer", "refPlaceholder": "z. B. IP2-10886", "refButton": "Suchen",
        "linksTitle": "Oder machen Sie hier weiter",
        "links": {"buy": "Immobilien kaufen", "rent": "Immobilien mieten", "places": "Unsere Lieblingsorte", "brochures": "Immobilien-Broschüren", "blog": "Blog", "contact": "Kontakt"},
        "title": "Seite nicht gefunden | Imperial Properties Mallorca",
        "description": "Die gesuchte Seite ist umgezogen oder existiert nicht mehr. Finden Sie Immobilien zum Kauf und zur Miete im Südwesten Mallorcas.",
    },
    "fr": {
        "crumbLabel": "Fil d'Ariane", "home": "Accueil", "current": "Page introuvable",
        "eyebrow": "Erreur 404", "h1": "Page introuvable",
        "lede": "La page que vous cherchez a été déplacée ou n'existe plus. Nos biens changent souvent : un lien vers un bien peut être périmé parce qu'il a été vendu ou loué.",
        "refTitle": "Vous cherchez un bien ?", "refLabel": "Numéro de référence", "refPlaceholder": "ex. IP2-10886", "refButton": "Rechercher",
        "linksTitle": "Ou continuez d'ici",
        "links": {"buy": "Biens à vendre", "rent": "Biens à louer", "places": "Nos lieux préférés", "brochures": "Brochures immobilières", "blog": "Blog", "contact": "Nous contacter"},
        "title": "Page introuvable | Imperial Properties Majorque",
        "description": "La page que vous cherchez a été déplacée ou n'existe plus. Trouvez des biens à vendre et à louer dans le sud-ouest de Majorque.",
    },
    "ru": {
        "crumbLabel": "Навигационная цепочка", "home": "Главная", "current": "Страница не найдена",
        "eyebrow": "Ошибка 404", "h1": "Страница не найдена",
        "lede": "Страница, которую вы ищете, перемещена или больше не существует. Наши объекты часто меняются, поэтому ссылка на объект может устареть: он уже продан или сдан.",
        "refTitle": "Ищете объект?", "refLabel": "Номер объекта", "refPlaceholder": "например, IP2-10886", "refButton": "Найти",
        "linksTitle": "Или продолжите отсюда",
        "links": {"buy": "Недвижимость на продажу", "rent": "Недвижимость в аренду", "places": "Любимые места", "brochures": "Брошюры объектов", "blog": "Блог", "contact": "Связаться с нами"},
        "title": "Страница не найдена | Imperial Properties Майорка",
        "description": "Страница, которую вы ищете, перемещена или больше не существует. Недвижимость на продажу и в аренду на юго-западе Майорки.",
    },
    "sv": {
        "crumbLabel": "Brödsmulor", "home": "Hem", "current": "Sidan hittades inte",
        "eyebrow": "Fel 404", "h1": "Sidan hittades inte",
        "lede": "Sidan du letar efter har flyttats eller finns inte längre. Våra bostäder byts ofta ut, så en länk till en bostad kan vara inaktuell eftersom den har sålts eller hyrts ut.",
        "refTitle": "Letar du efter en bostad?", "refLabel": "Referensnummer", "refPlaceholder": "t.ex. IP2-10886", "refButton": "Sök",
        "linksTitle": "Eller fortsätt härifrån",
        "links": {"buy": "Bostäder till salu", "rent": "Bostäder att hyra", "places": "Våra favoritplatser", "brochures": "Bostadsbroschyrer", "blog": "Blogg", "contact": "Kontakta oss"},
        "title": "Sidan hittades inte | Imperial Properties Mallorca",
        "description": "Sidan du letar efter har flyttats eller finns inte längre. Hitta bostäder till salu och att hyra i sydvästra Mallorca, eller kontakta oss.",
    },
}

ICONS = {"buy": "fa-house", "rent": "fa-key", "places": "fa-map-location-dot", "brochures": "fa-book-open", "blog": "fa-newspaper", "contact": "fa-envelope"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def page(lang):
    t, u = TEXT[lang], LINKS[lang]
    links = "\n".join(
        f'        <li><a href="{"#rwContactModal" if k == "contact" else u[k]}"><i class="fa-light {ICONS[k]}" aria-hidden="true"></i>{esc(t["links"][k])}</a></li>'
        for k in ("buy", "rent", "places", "brochures", "blog", "contact"))
    return f"""<nav class="wsBreadcrumbRow" aria-label="{esc(t['crumbLabel'])}">
  <div class="wsContainer">
    <ol>
      <li><a href="{u['home']}">{esc(t['home'])}</a></li>
      <li aria-current="page">{esc(t['current'])}</li>
    </ol>
  </div>
</nav>
<header class="wsPageHeader">
  <div class="wsContainer">
    <span class="wsEyebrow">{esc(t['eyebrow'])}</span>
    <h1>{esc(t['h1'])}</h1>
    <div class="wsIpLede">
      <p>{esc(t['lede'])}</p>
    </div>
  </div>
</header>

<section class="wsIpSection wsIpSectionTight">
  <div class="wsContainer wsNotFound">
    <form class="wsNotFoundSearch" method="get" action="{u['buy']}" role="search">
      <h2>{esc(t['refTitle'])}</h2>
      <label for="wsNotFoundRef">{esc(t['refLabel'])}</label>
      <div class="wsNotFoundRow">
        <input type="text" id="wsNotFoundRef" name="reference" placeholder="{esc(t['refPlaceholder'])}" autocomplete="off" autocapitalize="characters" spellcheck="false" enterkeyhint="search" required>
        <button type="submit" class="wsBtnIp wsBtnIpGold">{esc(t['refButton'])}</button>
      </div>
    </form>
    <nav class="wsNotFoundLinks" aria-labelledby="wsNotFoundLinksTitle">
      <h2 id="wsNotFoundLinksTitle">{esc(t['linksTitle'])}</h2>
      <ul>
{links}
      </ul>
    </nav>
  </div>
</section>
"""


if __name__ == "__main__":
    for lang in TEXT:
        assert 30 <= len(TEXT[lang]["title"]) <= 60, (lang, len(TEXT[lang]["title"]))
        assert 70 <= len(TEXT[lang]["description"]) <= 155, (lang, len(TEXT[lang]["description"]))
        open(f"articles/notFound.{lang}.html", "w", encoding="utf-8", newline="").write(page(lang))
    print("written:", ", ".join(f"articles/notFound.{lang}.html" for lang in TEXT))
