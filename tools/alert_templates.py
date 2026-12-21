"""Write the new-listing alert email templates (RealtyWare type 201), styled like the newsletter.

    python3 tools/alert_templates.py

Writes templates/new-listing.<lang>.<sales|rentals>.html (the template body) and
templates/new-listing.subjects.json. RealtyWare fills the [Group.Field] merge fields when it
sends an alert; [Thread.PropertySearch] is the client's saved search as a query string.
The look follows the standard newsletter (4 December 2026): Georgia headings, Arial text,
navy #14212e, gold #c9a86a, cream #f4f4f0, a white 600 px card and a navy footer.
"""
import json
from urllib.parse import quote

SITE = "https://www.imperial-properties.com"
LOGO = "https://media.realtyware.net/origins/44840e1891b9509a52c739e68c104369/documents/logo-with-abini-and-api-resized.png"
UTM = "utm_source=new-listing-[Property.SourceReference]&amp;utm_medium=email"

SEARCH = {
    "sales": {"en": "/en/buy", "es": "/es/comprar", "de": "/de/kaufen", "fr": "/fr/acheter", "ru": "/ru/kupit", "sv": "/sv/kopa"},
    "rentals": {"en": "/en/rent", "es": "/es/alquilar", "de": "/de/mieten", "fr": "/fr/louer", "ru": "/ru/arenda", "sv": "/sv/hyra"},
}

SOCIAL = [("Instagram", "https://www.instagram.com/imperialpropertiesmallorca"),
          ("LinkedIn", "https://www.linkedin.com/company/imperialpropertiesmallorca"),
          ("TikTok", "https://www.tiktok.com/@imperialpropertiees"),
          ("Facebook", "https://www.facebook.com/ImperialPropertiesCB")]

T = {
    "en": {
        "kicker": "New listing for you", "label": {"sales": "New listing · For sale", "rentals": "New listing · To rent"},
        "view": "View the property", "all": "See all your matching properties",
        "why": "You are receiving this because this property matches your search. If your requirements have changed, reply to this email or call us, and we will update them so you only hear about homes that suit you.",
        "wa": "WhatsApp us about this property", "wamsg": "Hello, I would like more information about [Property.Reference]",
        "contact": "Your contact", "offices": "Our offices",
        "santa": ("Santa Ponsa", "Main office"), "portals": ("Portals Nous", "Marina office"),
        "phones": ["(Spain)", "(UK)", "(Sweden)", "(USA)"],
        "hours": "Monday to Friday 9:30–18:00 · Saturday by appointment · WhatsApp anytime",
        "unsub": "Unsubscribe from property alerts",
        "est": "Est. 1985", "place": "Santa Ponsa, Mallorca", "reg": "Registry No.", "pn": "Portals Nous",
        "subject": {"sales": "New listing: [Property.Type] in [Property.Locality], [Property.Price.EUR] · [Property.Reference]",
                    "rentals": "New rental: [Property.Type] in [Property.Locality], [Property.Price.EUR] · [Property.Reference]"},
    },
    "es": {
        "kicker": "Nueva propiedad para usted", "label": {"sales": "Nueva propiedad · En venta", "rentals": "Nueva propiedad · En alquiler"},
        "view": "Ver la propiedad", "all": "Ver todas las propiedades de su búsqueda",
        "why": "Recibe este correo porque esta propiedad coincide con su búsqueda. Si sus requisitos han cambiado, responda a este correo o llámenos y los actualizaremos, para que solo le enviemos viviendas que le encajen.",
        "wa": "Consúltenos por WhatsApp", "wamsg": "Hola, me gustaría recibir más información sobre [Property.Reference]",
        "contact": "Su contacto", "offices": "Nuestras oficinas",
        "santa": ("Santa Ponsa", "Oficina principal"), "portals": ("Portals Nous", "Oficina del puerto"),
        "phones": ["(España)", "(Reino Unido)", "(Suecia)", "(EE. UU.)"],
        "hours": "Lunes a viernes 9:30–18:00 · Sábados con cita previa · WhatsApp a cualquier hora",
        "unsub": "Darse de baja de las alertas",
        "est": "Desde 1985", "place": "Santa Ponsa, Mallorca", "reg": "N.º de registro", "pn": "Portals Nous",
        "subject": {"sales": "Nueva propiedad: [Property.Type] en [Property.Locality], [Property.Price.EUR] · [Property.Reference]",
                    "rentals": "Nuevo alquiler: [Property.Type] en [Property.Locality], [Property.Price.EUR] · [Property.Reference]"},
    },
    "de": {
        "kicker": "Ein neues Objekt für Sie", "label": {"sales": "Neues Objekt · Zum Kauf", "rentals": "Neues Objekt · Zur Miete"},
        "view": "Zur Immobilie", "all": "Alle passenden Immobilien ansehen",
        "why": "Sie erhalten diese E-Mail, weil diese Immobilie zu Ihrer Suche passt. Haben sich Ihre Wünsche geändert, antworten Sie einfach oder rufen Sie uns an; wir passen Ihre Suche an, damit Sie nur Objekte erhalten, die zu Ihnen passen.",
        "wa": "Fragen Sie uns per WhatsApp", "wamsg": "Hallo, ich hätte gern mehr Informationen zu [Property.Reference]",
        "contact": "Ihr Ansprechpartner", "offices": "Unsere Büros",
        "santa": ("Santa Ponsa", "Hauptbüro"), "portals": ("Portals Nous", "Büro am Hafen"),
        "phones": ["(Spanien)", "(Großbritannien)", "(Schweden)", "(USA)"],
        "hours": "Montag bis Freitag 9:30–18:00 · Samstag nach Vereinbarung · WhatsApp jederzeit",
        "unsub": "Immobilien-Benachrichtigungen abbestellen",
        "est": "Seit 1985", "place": "Santa Ponsa, Mallorca", "reg": "Registernummer", "pn": "Portals Nous",
        "subject": {"sales": "Neues Objekt: [Property.Type] in [Property.Locality], [Property.Price.EUR] · [Property.Reference]",
                    "rentals": "Neu zur Miete: [Property.Type] in [Property.Locality], [Property.Price.EUR] · [Property.Reference]"},
    },
    "fr": {
        "kicker": "Un nouveau bien pour vous", "label": {"sales": "Nouveau bien · À vendre", "rentals": "Nouveau bien · À louer"},
        "view": "Voir le bien", "all": "Voir tous les biens de votre recherche",
        "why": "Vous recevez cet e-mail parce que ce bien correspond à votre recherche. Si vos critères ont changé, répondez à cet e-mail ou appelez-nous : nous les mettrons à jour pour ne vous envoyer que des biens qui vous conviennent.",
        "wa": "Écrivez-nous sur WhatsApp", "wamsg": "Bonjour, je souhaiterais plus d'informations sur [Property.Reference]",
        "contact": "Votre contact", "offices": "Nos agences",
        "santa": ("Santa Ponsa", "Agence principale"), "portals": ("Portals Nous", "Agence du port"),
        "phones": ["(Espagne)", "(Royaume-Uni)", "(Suède)", "(États-Unis)"],
        "hours": "Du lundi au vendredi 9h30–18h00 · Samedi sur rendez-vous · WhatsApp à tout moment",
        "unsub": "Se désabonner des alertes",
        "est": "Depuis 1985", "place": "Santa Ponsa, Majorque", "reg": "N° d’enregistrement", "pn": "Portals Nous",
        "subject": {"sales": "Nouveau bien : [Property.Type] à [Property.Locality], [Property.Price.EUR] · [Property.Reference]",
                    "rentals": "Nouvelle location : [Property.Type] à [Property.Locality], [Property.Price.EUR] · [Property.Reference]"},
    },
    "ru": {
        "kicker": "Новый объект для вас", "label": {"sales": "Новый объект · Продажа", "rentals": "Новый объект · Аренда"},
        "view": "Смотреть объект", "all": "Все объекты по вашему запросу",
        "why": "Вы получили это письмо, потому что объект соответствует вашему запросу. Если ваши требования изменились, ответьте на это письмо или позвоните нам, и мы обновим поиск, чтобы присылать только подходящие вам объекты.",
        "wa": "Написать нам в WhatsApp", "wamsg": "Здравствуйте, пришлите, пожалуйста, больше информации об объекте [Property.Reference]",
        "contact": "Ваш контакт", "offices": "Наши офисы",
        "santa": ("Санта-Понса", "Главный офис"), "portals": ("Порталс-Ноус", "Офис у марины"),
        "phones": ["(Испания)", "(Великобритания)", "(Швеция)", "(США)"],
        "hours": "Понедельник–пятница 9:30–18:00 · Суббота по договорённости · WhatsApp в любое время",
        "unsub": "Отписаться от уведомлений",
        "est": "С 1985 года", "place": "Санта-Понса, Майорка", "reg": "Рег. №", "pn": "Порталс-Ноус",
        "subject": {"sales": "Новый объект: [Property.Type], [Property.Locality], [Property.Price.EUR] · [Property.Reference]",
                    "rentals": "Новая аренда: [Property.Type], [Property.Locality], [Property.Price.EUR] · [Property.Reference]"},
    },
    "sv": {
        "kicker": "En ny bostad för dig", "label": {"sales": "Ny bostad · Till salu", "rentals": "Ny bostad · Att hyra"},
        "view": "Se bostaden", "all": "Se alla bostäder som matchar din sökning",
        "why": "Du får det här mejlet eftersom bostaden matchar din sökning. Om dina önskemål har ändrats, svara på mejlet eller ring oss så uppdaterar vi dem, så att du bara får bostäder som passar dig.",
        "wa": "Skriv till oss på WhatsApp", "wamsg": "Hej, jag vill gärna veta mer om [Property.Reference]",
        "contact": "Din kontakt", "offices": "Våra kontor",
        "santa": ("Santa Ponsa", "Huvudkontor"), "portals": ("Portals Nous", "Kontoret vid hamnen"),
        "phones": ["(Spanien)", "(Storbritannien)", "(Sverige)", "(USA)"],
        "hours": "Måndag–fredag 9:30–18:00 · Lördag efter överenskommelse · WhatsApp när som helst",
        "unsub": "Avsluta bostadsbevakningen",
        "est": "Sedan 1985", "place": "Santa Ponsa, Mallorca", "reg": "Registreringsnummer", "pn": "Portals Nous",
        "subject": {"sales": "Ny bostad: [Property.Type] i [Property.Locality], [Property.Price.EUR] · [Property.Reference]",
                    "rentals": "Ny att hyra: [Property.Type] i [Property.Locality], [Property.Price.EUR] · [Property.Reference]"},
    },
}

G = "font-family:Georgia,serif;"
A = "font-family:Arial,Helvetica,sans-serif;"


def body(lang, kind):
    t = T[lang]
    url = f"[Property.Url]&amp;{UTM}"
    wa = "https://wa.me/34971692434?text=" + quote(t["wamsg"], safe="[]")
    search = f"{SITE}{SEARCH[kind][lang]}?[Thread.PropertySearch]"
    photo = lambda field, w, alt: (f'<a href="{url}" target="_blank"><img src="[Property.{field}]" width="{w}" alt="{alt}" '
                                   f'style="display:block;width:100%;max-width:{w}px;height:auto;border:0;" /></a>')
    sp_phones = "".join(f'<a href="tel:{n.replace(" ", "")}" style="color:#3a3a3a;text-decoration:none;">{n}</a> {c}<br />'
                        for n, c in zip(["+34 971 692 434", "+44 208 089 7182", "+46 812 400 455", "+1 646 980 4180"], t["phones"]))
    social = '<td style="padding:0 2px;color:#9aa3ad;">&middot;</td>'.join(
        f'<td style="padding:0 5px;"><a href="{u}" target="_blank" style="color:#f4f4f0;{G}font-size:12px;text-decoration:none;letter-spacing:0.5px;">{n}</a></td>' for n, u in SOCIAL)
    return f"""<table lang="{lang}" dir="ltr" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#f4f4f0;" bgcolor="#f4f4f0">
<tr><td align="center" style="padding:32px 16px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background-color:#ffffff;" bgcolor="#ffffff">

<tr><td align="center" style="padding:32px 20px 0 20px;">
<a href="{SITE}/{lang}" target="_blank"><img src="{LOGO}" width="400" alt="Imperial Properties Mallorca" style="display:block;margin:0 auto;width:100%;max-width:400px;height:auto;border:0;" /></a>
</td></tr>
<tr><td align="center" style="padding:14px 40px 22px 40px;">
<p style="margin:0;{G}font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#14212e;">{t['kicker']}</p>
</td></tr>

<tr><td style="padding:0 40px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td bgcolor="#14212e" style="background-color:#14212e;padding:30px 30px 26px 30px;">
<p style="margin:0 0 10px 0;{G}font-size:11px;letter-spacing:3px;text-transform:uppercase;color:#c9a86a;text-align:center;">{t['label'][kind]} &middot; [Property.Locality]</p>
<h1 style="margin:0 0 14px 0;{G}font-size:24px;font-weight:normal;line-height:1.3;color:#f4f4f0;text-align:center;">[Property.GeneratedTitle]</h1>
<table role="presentation" width="60" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td style="border-top:1px solid #c9a86a;font-size:1px;line-height:1px;">&nbsp;</td></tr></table>
</td></tr></table>
</td></tr>
<tr><td style="padding:0 40px;">{photo('Image1Url', 520, '[Property.GeneratedTitle]')}</td></tr>
<tr><td style="padding:6px 40px 0 40px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td width="49%" valign="top">{photo('ImageUrl.2', 257, '[Property.Type], [Property.Locality]')}</td>
<td width="2%" style="font-size:1px;line-height:1px;">&nbsp;</td>
<td width="49%" valign="top">{photo('ImageUrl.3', 257, '[Property.Type], [Property.Locality]')}</td>
</tr></table>
</td></tr>

<tr><td style="padding:22px 40px 0 40px;">
<p style="margin:0 0 6px 0;{G}font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:#c9a86a;">[Property.Reference] &middot; [Property.Type] &middot; [Property.Locality]</p>
<p style="margin:0 0 12px 0;{G}font-size:28px;font-weight:bold;line-height:1.2;color:#14212e;">[Property.Price.EUR]</p>
<p style="margin:0 0 22px 0;{A}font-size:14px;line-height:1.7;color:#3a3a3a;">[Property.Summary]</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td bgcolor="#c9a86a" align="center" style="background-color:#c9a86a;"><a href="{url}" target="_blank" style="display:block;padding:15px 10px;{G}font-size:13px;letter-spacing:3px;text-transform:uppercase;color:#14212e;text-decoration:none;">{t['view']} &rarr;</a></td>
</tr></table>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:10px;"><tr>
<td bgcolor="#25d366" align="center" style="background-color:#25d366;"><a href="{wa}" target="_blank" style="display:block;padding:14px 10px;{G}font-size:13px;letter-spacing:2px;text-transform:uppercase;color:#14212e;text-decoration:none;">{t['wa']}</a></td>
</tr></table>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:10px;"><tr>
<td align="center" style="border:1px solid #14212e;"><a href="{search}" target="_blank" style="display:block;padding:13px 10px;{G}font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#14212e;text-decoration:none;">{t['all']}</a></td>
</tr></table>
<p style="margin:20px 0 0 0;{A}font-size:13px;line-height:1.7;color:#666666;">{t['why']}</p>
</td></tr>

<tr><td style="padding:26px 40px 0 40px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="border-top:1px solid #e6e2da;font-size:1px;line-height:1px;">&nbsp;</td></tr></table></td></tr>
<tr><td style="padding:22px 40px 0 40px;">
<p style="margin:0 0 6px 0;{G}font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#c9a86a;">{t['contact']}</p>
<p style="margin:0;{G}font-size:18px;color:#14212e;">[User.Forename] [User.Surname]</p>
<p style="margin:4px 0 0 0;{A}font-size:14px;line-height:1.7;color:#3a3a3a;"><a href="mailto:[User.Email]" style="color:#14212e;">[User.Email]</a> &nbsp;&middot;&nbsp; <a href="tel:[User.Phone]" style="color:#14212e;text-decoration:none;">[User.Phone]</a></p>
</td></tr>

<tr><td style="padding:24px 40px 32px 40px;">
<p style="margin:0 0 12px 0;{G}font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#c9a86a;">{t['offices']}</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td width="50%" valign="top" style="padding-right:12px;{A}font-size:12px;line-height:1.7;color:#3a3a3a;">
<p style="margin:0;{G}font-size:16px;color:#14212e;">{t['santa'][0]}</p>
<p style="margin:0 0 8px 0;{G}font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#888888;">{t['santa'][1]}</p>
Avinguda del Rei Jaume I, 111, Local 5<br />07180 Santa Ponça, Illes Balears<br /><br />{sp_phones}
<a href="mailto:info@imperial-properties.com" style="color:#14212e;">info@imperial-properties.com</a>
</td>
<td width="50%" valign="top" style="padding-left:12px;{A}font-size:12px;line-height:1.7;color:#3a3a3a;">
<p style="margin:0;{G}font-size:16px;color:#14212e;">{t['portals'][0]}</p>
<p style="margin:0 0 8px 0;{G}font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:#888888;">{t['portals'][1]}</p>
Ctra. Andratx, 35<br />07181 Portals Nous, Illes Balears<br /><br />
<a href="tel:+34871153548" style="color:#3a3a3a;text-decoration:none;">+34 871 15 35 48</a><br />
<a href="https://wa.me/34971692434" target="_blank" style="color:#14212e;">WhatsApp</a><br />
<a href="mailto:info@imperial-properties.com" style="color:#14212e;">info@imperial-properties.com</a>
</td>
</tr></table>
<p style="margin:14px 0 0 0;{A}font-size:12px;line-height:1.6;color:#666666;">{t['hours']}</p>
</td></tr>
</table>

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background-color:#14212e;" bgcolor="#14212e">
<tr><td align="center" style="padding:32px 10px 16px 10px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>{social}</tr></table>
</td></tr>
<tr><td align="center" style="padding:0 20px;">
<p style="margin:0 0 8px 0;"><a href="{SITE}/{lang}" target="_blank" style="color:#f4f4f0;{G}font-size:13px;text-decoration:none;">imperial-properties.com</a></p>
<p style="margin:0 0 4px 0;color:#888888;{G}font-size:11px;line-height:1.6;">Imperial Properties Inmobiliaria CB &nbsp;&middot;&nbsp; {t['est']} &nbsp;&middot;&nbsp; {t['place']}</p>
<p style="margin:0 0 4px 0;color:#9aa3ad;{G}font-size:10px;">{t['reg']} GOIBE724294/2024 &nbsp;&middot;&nbsp; {t['pn']}: GOIBE722697/2024 &nbsp;&middot;&nbsp; ABINI &amp; API</p>
<p style="margin:0 0 20px 0;color:#9aa3ad;{G}font-size:10px;"><a href="[Agency.UnsubscribeUrl]" style="color:#9aa3ad;text-decoration:underline;">{t['unsub']}</a></p>
</td></tr>
</table>

</td></tr>
</table>
"""


if __name__ == "__main__":
    subjects = {}
    for lang in T:
        for kind in ("sales", "rentals"):
            open(f"templates/new-listing.{lang}.{kind}.html", "w", encoding="utf-8", newline="").write(body(lang, kind))
            subjects[f"{lang}.{kind}"] = T[lang]["subject"][kind]
    json.dump(subjects, open("templates/new-listing.subjects.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("written: 12 templates and their subjects")
