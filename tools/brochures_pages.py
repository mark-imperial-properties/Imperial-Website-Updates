"""Write the brochures section page in every language from one card list.

    python3 tools/brochures_pages.py

Writes articles/brochures.<lang>.html. To add a brochure, add it to BROCHURES and its
wording to each language in TEXT, then publish the five pages.
"""
import json
import re

from brochure_list import BROCHURES, CDN, brochure_href

TEXT = {
    "en": {
        "button": "Brochure",
        "crumbLabel": "Breadcrumb", "home": "Home", "buy": "Buy", "buyPath": "/en/buy", "current": "Brochures",
        "eyebrow": "Exclusive homes · South West Mallorca", "h1": "Property Brochures",
        "lede": "Turn the pages of our brochures for selected homes, with photographs, floor areas, the location and a 3D tour where we have one. Each opens full screen and works on a phone, tablet or computer, and you can print it or save it as a PDF.",
        "open": "Open brochure", "view": "View the property", "alt": "Brochure cover: {}",
        "cards": {
            "ip2-10918": ("El Toro · Port Adriano", "Seafront Apartment", "IP2-10918 · Two bedrooms · 102 m² · Open sea views"),
            "ip2-10926": ("Calvià Village", "Historic Stone House", "IP2-10926 · Four bedrooms · 224 m² · Pool"),
            "ip9-10184": ("Nova Santa Ponsa", "Newly Built Villa with Sea Views", "IP9-10184 · Four bedrooms · 536 m² · Infinity pool"),
            "ip2-10337": ("Port d'Andratx", "Three Villas Above Port Andratx", "IP2-10337 · Twelve bedrooms · 3,899 m²"),
            "ip2-10322": ("Sol de Mallorca · Calvià", "Frontline Villa", "IP2-10322 · Five bedrooms · Direct sea access"),
            "ip2-10886": ("Nova Santa Ponsa", "Garden Apartment", "IP2-10886 · Two bedrooms · Private garden")}},
    "es": {
        "button": "Folleto",
        "crumbLabel": "Ruta de navegación", "home": "Inicio", "buy": "Comprar", "buyPath": "/es/comprar", "current": "Folletos",
        "eyebrow": "Propiedades exclusivas · Suroeste de Mallorca", "h1": "Folletos de propiedades",
        "lede": "Hojee nuestros folletos de propiedades seleccionadas, con fotografías, superficies, la ubicación y un recorrido 3D cuando lo hay. Cada folleto se abre a pantalla completa, funciona en el móvil, la tableta o el ordenador, y puede imprimirlo o guardarlo como PDF.",
        "open": "Abrir folleto", "view": "Ver la propiedad", "alt": "Portada del folleto: {}",
        "cards": {
            "ip2-10918": ("El Toro · Port Adriano", "Apartamento frente al mar", "IP2-10918 · Dos dormitorios · 102 m² · Vistas abiertas al mar"),
            "ip2-10926": ("Calvià pueblo", "Casa de piedra histórica", "IP2-10926 · Cuatro dormitorios · 224 m² · Piscina"),
            "ip9-10184": ("Nova Santa Ponsa", "Villa de nueva construcción con vistas al mar", "IP9-10184 · Cuatro dormitorios · 536 m² · Piscina infinita"),
            "ip2-10337": ("Port d'Andratx", "Tres villas sobre Port d'Andratx", "IP2-10337 · Doce dormitorios · 3.899 m²"),
            "ip2-10322": ("Sol de Mallorca · Calvià", "Villa en primera línea de mar", "IP2-10322 · Cinco dormitorios · Acceso directo al mar"),
            "ip2-10886": ("Nova Santa Ponsa", "Apartamento con jardín", "IP2-10886 · Dos dormitorios · Jardín privado")}},
    "de": {
        "button": "Broschüre",
        "crumbLabel": "Brotkrümelnavigation", "home": "Startseite", "buy": "Kaufen", "buyPath": "/de/kaufen", "current": "Broschüren",
        "eyebrow": "Exklusive Immobilien · Südwesten Mallorcas", "h1": "Immobilien-Broschüren",
        "lede": "Blättern Sie durch unsere Broschüren zu ausgewählten Immobilien, mit Fotos, Flächenangaben, der Lage und einem 3D-Rundgang, wo es einen gibt. Jede Broschüre öffnet sich im Vollbild, funktioniert auf Smartphone, Tablet und Computer und lässt sich drucken oder als PDF speichern.",
        "open": "Broschüre öffnen", "view": "Zur Immobilie", "alt": "Titelseite der Broschüre: {}",
        "cards": {
            "ip2-10918": ("El Toro · Port Adriano", "Apartment direkt am Meer", "IP2-10918 · Zwei Schlafzimmer · 102 m² · Freier Meerblick"),
            "ip2-10926": ("Dorf Calvià", "Historisches Steinhaus", "IP2-10926 · Vier Schlafzimmer · 224 m² · Pool"),
            "ip9-10184": ("Nova Santa Ponsa", "Neubauvilla mit Meerblick", "IP9-10184 · Vier Schlafzimmer · 536 m² · Infinity-Pool"),
            "ip2-10337": ("Port d'Andratx", "Drei Villen über Port d'Andratx", "IP2-10337 · Zwölf Schlafzimmer · 3.899 m²"),
            "ip2-10322": ("Sol de Mallorca · Calvià", "Villa in erster Meereslinie", "IP2-10322 · Fünf Schlafzimmer · Direkter Zugang zum Meer"),
            "ip2-10886": ("Nova Santa Ponsa", "Gartenwohnung", "IP2-10886 · Zwei Schlafzimmer · Privater Garten")}},
    "fr": {
        "button": "Brochure",
        "crumbLabel": "Fil d'Ariane", "home": "Accueil", "buy": "Acheter", "buyPath": "/fr/acheter", "current": "Brochures",
        "eyebrow": "Biens d'exception · Sud-ouest de Majorque", "h1": "Brochures immobilières",
        "lede": "Feuilletez nos brochures consacrées à une sélection de biens, avec photos, surfaces, emplacement et visite virtuelle en 3D lorsqu'elle existe. Chaque brochure s'ouvre en plein écran, fonctionne sur téléphone, tablette ou ordinateur, et peut être imprimée ou enregistrée en PDF.",
        "open": "Ouvrir la brochure", "view": "Voir le bien", "alt": "Couverture de la brochure : {}",
        "cards": {
            "ip2-10918": ("El Toro · Port Adriano", "Appartement en bord de mer", "IP2-10918 · Deux chambres · 102 m² · Vue dégagée sur la mer"),
            "ip2-10926": ("Village de Calvià", "Maison en pierre historique", "IP2-10926 · Quatre chambres · 224 m² · Piscine"),
            "ip9-10184": ("Nova Santa Ponsa", "Villa neuve avec vue sur la mer", "IP9-10184 · Quatre chambres · 536 m² · Piscine à débordement"),
            "ip2-10337": ("Port d'Andratx", "Trois villas au-dessus de Port d'Andratx", "IP2-10337 · Douze chambres · 3 899 m²"),
            "ip2-10322": ("Sol de Mallorca · Calvià", "Villa en front de mer", "IP2-10322 · Cinq chambres · Accès direct à la mer"),
            "ip2-10886": ("Nova Santa Ponsa", "Appartement avec jardin", "IP2-10886 · Deux chambres · Jardin privatif")}},
    "ru": {
        "button": "Брошюра",
        "crumbLabel": "Навигационная цепочка", "home": "Главная", "buy": "Купить", "buyPath": "/ru/kupit", "current": "Брошюры",
        "eyebrow": "Эксклюзивная недвижимость · Юго-запад Майорки", "h1": "Брошюры объектов",
        "lede": "Листайте наши брошюры избранных объектов: фотографии, площади, расположение и 3D-тур, если он есть. Каждая брошюра открывается на весь экран, работает на телефоне, планшете и компьютере, её можно распечатать или сохранить в PDF.",
        "open": "Открыть брошюру", "view": "Смотреть объект", "alt": "Обложка брошюры: {}",
        "cards": {
            "ip2-10918": ("Эль-Торо · Порт-Адриано", "Квартира на берегу моря", "IP2-10918 · Две спальни · 102 м² · Открытый вид на море"),
            "ip2-10926": ("Деревня Кальвия", "Исторический каменный дом", "IP2-10926 · Четыре спальни · 224 м² · Бассейн"),
            "ip9-10184": ("Нова Санта-Понса", "Новая вилла с видом на море", "IP9-10184 · Четыре спальни · 536 м² · Бассейн-инфинити"),
            "ip2-10337": ("Порт-д'Андрач", "Три виллы над Порт-д'Андрачем", "IP2-10337 · Двенадцать спален · 3 899 м²"),
            "ip2-10322": ("Соль-де-Майорка · Кальвия", "Вилла на первой линии моря", "IP2-10322 · Пять спален · Прямой выход к морю"),
            "ip2-10886": ("Нова Санта-Понса", "Апартаменты с садом", "IP2-10886 · Две спальни · Собственный сад")}},
    "sv": {
        "button": "Broschyr",
        "crumbLabel": "Brödsmulor", "home": "Hem", "buy": "Köpa", "buyPath": "/sv/kopa", "current": "Broschyrer",
        "eyebrow": "Exklusiva bostäder · Sydvästra Mallorca", "h1": "Bostadsbroschyrer",
        "lede": "Bläddra i våra broschyrer för utvalda bostäder, med fotografier, boytor, läge och en 3D-visning när vi har en. Varje broschyr öppnas i helskärm och fungerar på mobil, surfplatta och dator, och du kan skriva ut den eller spara den som PDF.",
        "open": "Öppna broschyren", "view": "Se bostaden", "alt": "Broschyromslag: {}",
        "cards": {
            "ip2-10918": ("El Toro · Port Adriano", "Lägenhet vid havet", "IP2-10918 · Två sovrum · 102 m² · Öppen havsutsikt"),
            "ip2-10926": ("Byn Calvià", "Historiskt stenhus", "IP2-10926 · Fyra sovrum · 224 m² · Pool"),
            "ip9-10184": ("Nova Santa Ponsa", "Nybyggd villa med havsutsikt", "IP9-10184 · Fyra sovrum · 536 m² · Infinitypool"),
            "ip2-10337": ("Port d'Andratx", "Tre villor ovanför Port Andratx", "IP2-10337 · Tolv sovrum · 3\u00a0899 m²"),
            "ip2-10322": ("Sol de Mallorca · Calvià", "Villa i första läge", "IP2-10322 · Fem sovrum · Direkt tillgång till havet"),
            "ip2-10886": ("Nova Santa Ponsa", "Lägenhet med trädgård", "IP2-10886 · Två sovrum · Egen trädgård")}},
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def page(lang):
    t = TEXT[lang]
    cards = []
    for b in BROCHURES:
        where, title, facts = t["cards"][b["ref"]]
        place = where.split(" · ")[0]
        letters = lambda s: re.sub(r"\W", "", s).lower()
        described = title if letters(place)[-6:] in letters(title) else f"{title}, {place}"
        href = brochure_href(b["ref"], lang)
        cards.append(f"""      <article class="wsBrochureCard">
        <a class="wsBrochureCover" href="{href}" target="_blank" rel="noopener">
          <img src="{CDN}/{b.get('cover', 'brochure-' + b['ref'] + '-cover.jpg')}" alt="{esc(t['alt'].format(described))}" width="811" height="1147" loading="lazy">
        </a>
        <span class="wsBrochureWhere">{esc(where)}</span>
        <h2><a href="{href}" target="_blank" rel="noopener">{esc(title)}</a></h2>
        <p class="wsBrochureFacts">{esc(facts)}</p>
        <p class="wsBrochureLinks">
          <a class="wsBtnIp wsBtnIpGold" href="{href}" target="_blank" rel="noopener">{esc(t['open'])}</a>
          <a class="wsBrochureProperty" href="{b['property'][lang]}">{esc(t['view'])}</a>
        </p>
      </article>
""")
    return f"""<nav class="wsBreadcrumbRow" aria-label="{esc(t['crumbLabel'])}">
  <div class="wsContainer">
    <ol>
      <li><a href="/{lang}">{esc(t['home'])}</a></li>
      <li><a href="{t['buyPath']}">{esc(t['buy'])}</a></li>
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
  <div class="wsContainer">
    <div class="wsBrochureGrid">

{chr(10).join(cards)}
    </div>
  </div>
</section>
"""


def property_button():
    """The body fragment that adds a Brochure button to each property page that has one."""
    links = {b["ref"].upper(): {lang: brochure_href(b["ref"], lang) for lang in TEXT} for b in BROCHURES}
    labels = {lang: TEXT[lang]["button"] for lang in TEXT}
    return """<script>
/* Property pages: a Brochure button beside WhatsApp and Call when the property has a brochure.
   Written by tools/brochures_pages.py; the row itself comes from the "Property contact buttons" fragment. */
(function () {
    var BROCHURES = %s;
    var LABELS = %s;
    function add() {
        var ref = location.pathname.match(/\\/(IP\\d+-\\d+)-/i);
        var byLang = ref && BROCHURES[ref[1].toUpperCase()];
        var lang = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
        var href = byLang && (byLang[lang] || byLang.en);
        if (!href || document.getElementById("wsPropertyBrochure")) return true;
        var row = document.getElementById("wsPropertyContact");
        if (!row) return false;
        var a = document.createElement("a");
        a.id = "wsPropertyBrochure";
        a.className = "wsBtnIp wsBtnIpOutlineDark wsPropertyBrochure";
        a.href = href;
        a.target = "_blank";
        a.rel = "noopener";
        a.textContent = LABELS[(document.documentElement.lang || "en").slice(0, 2).toLowerCase()] || LABELS.en;
        row.appendChild(a);
        return true;
    }
    function start() {
        var detail = document.getElementById("rwPropertyDetail");
        if (!detail || add()) return;
        // The contact row may be added after this runs: wait for it
        var watcher = new MutationObserver(function () { if (add()) watcher.disconnect(); });
        watcher.observe(detail, { childList: true, subtree: true });
        setTimeout(function () { watcher.disconnect(); }, 10000);
    }
    window.rwReady = window.rwReady || [];
    window.rwReady.push(start);
})();
</script>
""" % (json.dumps(links, ensure_ascii=False), json.dumps(labels, ensure_ascii=False))


for lang in TEXT:
    open(f"articles/brochures.{lang}.html", "w", encoding="utf-8", newline="").write(page(lang))
open("articles/propertyBrochureButton.html", "w", encoding="utf-8", newline="").write(property_button())
print("written:", ", ".join(f"articles/brochures.{lang}.html" for lang in TEXT), "and articles/propertyBrochureButton.html")
