# RealtyWare templates: what we know

From Gerrit's **RealtyWare API guide** (21 December 2026, https://claude.ai/artifact/RbXxQnnGdajVok6YbmPRH3, shared from RealtyWare; this session could not open it, Mark pasted it) and from the templates themselves. Check the guide for anything newer.

## Calls

| Call | What it does |
|---|---|
| `GET templates` | The agency's templates without subject and body; filters `language`, `category`, `type`, `defaultFor` (a user id) |
| `GET templates/{id}` | One template with `subject` and `body` |
| `POST templates` | Create one; answers its id |
| `PUT templates/{id}` | Change one; send only the changed fields |
| `DELETE templates/{id}` | Delete one (permanent: there is no undo) |
| `GET session/settings` | The API user's permissions per area (`templates`, `websites`, …), the agency's languages, locale and users |

The API cannot merge, preview or send a template: check a change by writing an email with it in the RealtyWare app.

## Fields

`name` (50, required), `category` (0 none, 1 email, 2 contacts, 3 properties, 4 sales, 5 rentals, 6 hidden), `type` (0 general, 101 header, 102 signature, 103 footer, 201 mail merge, 202 viewing notice to the owner, 204 drip email; 203 is used by this agency's "Event details" templates but not documented), `language` (empty: any), `locale` (number and date format, such as `en-GB`), `defaultForUserId`, `subject` (150), `body` (64,000; HTML kept as it is), and read-only `created`, `createdById`, `modified`, `modifiedById`.

An email written with templates is built from the header (101), the chosen template, the user's signature (102) and the footer (103), each picked by language and user.

## Merge fields

`[Group.Field]`, filled when the template is used:

| Group | Fields |
|---|---|
| Agency | Name, Email, LogoUrl, UnsubscribeUrl |
| Contact, AlternateContact | Name, Title, Salutation, Forename, Surname, CompanyName, PersonalEmail, WorkEmail, AlternateEmail, PersonalPhone, WorkPhone, AlternatePhone |
| Property | Reference, Title, GeneratedTitle, Summary, Description, Price, Type, Street1, Street2, PostalCode, Locality, Municipality, CadastralReference, Url, ImageUrl, PdfUrl; a language can follow (`[Property.Description.de]`); `[Property.ImageUrl.2]` is the second photo |
| User | Forename, Surname, Email, Phone |
| Event | Start, End, Location (`.Date`, `.Time`) |
| Booking | Reference, CheckIn, CheckOut, Nights, Guests |

`[{templateId}]` merges another template in (body only, at most three levels). Everything in square brackets is a merge field: unknown ones become empty, so never use brackets for anything else. Values are inserted without HTML escaping.

The agency's older templates also use fields the guide doesn't list, such as `[Property.Image1Url]`, `[Property.Price.EUR]`, `[Property.SourceReference]` and `[Thread.PropertySearch]` (the client's saved search, as a query string). They are in templates in use, so leave them as they are unless RealtyWare says otherwise.

## How we change templates here

1. Read the template right before changing it; if `modified` is newer than your copy, someone changed it.
2. Save the current version in `backups/` (JSON as the API returns it).
3. `PUT` only the changed fields, read it back, and check that nothing else changed.
4. Save the new version in `templates/` and commit.
5. Ask Mark to check it by writing a test email to himself in RealtyWare.

Email HTML is not web HTML: tables and inline styles, at most 600 px wide, full `https://` image addresses with `alt` and `width`.
