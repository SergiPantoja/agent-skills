# Finding reference sites

The tour needs real sites made by people, for the owner to react to. No check can prove a site had no AI involvement. These rules lower the odds.

## Vetting

- Prefer sites credited to a named studio or designer (Awwwards, Siteinspire and Httpster credit them), organizations with a long design history (museums, publishers, game studios, hardware makers), and personal sites of people known for their own work.
- Prefer designs that a gallery featured before 2023, or that clearly predate it.
- Skip template marketplaces (Framer, Webflow and ThemeForest showcases), Dribbble and Behance concept shots (they were never shipped), AI site-builder showcases, and any page with antislop Part 1 tells: sparkle icons, blue-to-purple gradients, invented stats, "AI-powered" badges.
- Skip the references AI design defaults to, unless the owner names them: Linear, Vercel, Stripe, Notion, Apple (antislop R-30).
- Check each URL in this session before showing it:
  `curl -s -o /dev/null -L --max-time 15 -A "Mozilla/5.0" -w '%{http_code}' <url>`
  200 means it loads. 403 or 429 usually means the site blocks scripts but is up; show it, and say you could not load it yourself. Drop anything else.
- Sites get redesigned. Unless you looked at the page in this session, don't describe its visuals. Give the direction it was picked for and let the owner look.

## Galleries

Search these for the owner's field (for example `site:awwwards.com <field>`) or browse their categories.

| Gallery | Good for |
|---|---|
| [Awwwards](https://www.awwwards.com/websites/) | Expressive, high-energy sites; credits the agency |
| [Siteinspire](https://www.siteinspire.com/) | Calmer, typographic sites; filter by style and subject |
| [Httpster](https://httpster.net/) | Mixed styles, credits the designer |
| [Minimal Gallery](https://minimal.gallery/) | Restrained, whitespace-led sites |
| [One Page Love](https://onepagelove.com/) | Single-page sites and portfolios |
| [Land-book](https://land-book.com/) | Landing pages by category |
| [Hoverstates](https://hoverstat.es/) | Experimental, interaction-heavy sites |
| [Brutalist Websites](https://brutalistwebsites.com/) | Raw, unpolished, deliberate roughness |
| [Typewolf site of the day](https://www.typewolf.com/site-of-the-day) | Type-led sites; names the fonts used |
| [Fonts In Use](https://fontsinuse.com/) | Type in print, packaging, games and web; names the fonts |
| [Game UI Database](https://www.gameuidatabase.com/) | Game interfaces by game and screen type |
| [Interface In Game](https://interfaceingame.com/) | Game interface screenshots |
| [Mobbin](https://mobbin.com/) | Mobile and web app screens; needs a login |
| [Are.na](https://www.are.na/) | The owner's own boards, if they have any, are the best source of all |

## Seed list

Checked live on 2026-10-14 (sites marked * returned 403 to scripts but are up). Use these only to fill gaps the gallery search leaves, and check them again before showing them. Notes say why a site is on the list, not how it looks today.

Editorial and type-led:
- [The Pudding](https://pudding.cool/): visual essays, each story designed on its own terms
- [The Guardian](https://www.theguardian.com/): dense news typography
- [e-flux](https://www.e-flux.com/): art publishing, text first
- [It's Nice That](https://www.itsnicethat.com/): design culture magazine

Studios and culture:
- [Pentagram](https://www.pentagram.com/)
- [MoMA](https://www.moma.org/)
- [Rijksmuseum](https://www.rijksmuseum.nl/)
- [Stedelijk Museum](https://www.stedelijk.nl/)
- [Walker Art Center](https://walkerart.org/)
- [Barbican](https://www.barbican.org.uk/)

Utilitarian, information first:
- [GOV.UK](https://www.gov.uk/): antislop's anchor for ENERGY 1
- [Wikipedia](https://en.wikipedia.org/)
- [Hacker News](https://news.ycombinator.com/)
- [Berkshire Hathaway](https://www.berkshirehathaway.com/): famously plain HTML

Playful and toy-like:
- [Neal.fun](https://neal.fun/)*
- [Panic](https://panic.com/)
- [Poolsuite](https://poolsuite.net/): retro desktop
- [Cameron's World](https://www.cameronsworld.net/): GeoCities collage
- [Space Jam (1996)](https://www.spacejam.com/1996/): the original site, preserved

Hardware and goods with a strong identity:
- [Teenage Engineering](https://teenage.engineering/)
- [Nothing](https://nothing.tech/)
- [Aesop](https://www.aesop.com/)*
- [Patagonia](https://www.patagonia.com/)

Games and game tools:
- [Dota 2](https://www.dota2.com/home)
- [Supergiant Games](https://www.supergiantgames.com/)
- [Devolver Digital](https://www.devolverdigital.com/)
- [Annapurna Interactive](https://annapurnainteractive.com/)
- [OpenDota](https://www.opendota.com/): data-dense stats tool
- [Dotabuff](https://www.dotabuff.com/)*
- [STRATZ](https://stratz.com/)*
- [Liquipedia Dota 2](https://liquipedia.net/dota2/)*

Personal and independent:
- [Bartosz Ciechanowski](https://ciechanow.ski/): interactive explainers
- [Maggie Appleton](https://maggieappleton.com/): illustrated digital garden
- [Gwern](https://gwern.net/): dense long-form typography
- [Julia Evans](https://jvns.ca/)
- [Robin Sloan](https://www.robinsloan.com/)
