# Instagram autopost – Infosoft Technology

One Instagram account: **@infosoftechnology** (Buffer org `6b05e12ae2cdcd6d0976d44f`, channel `6b05e1688541f09ecb8f4b86`).
One Facebook Page: **InfoSoft Technology Inc** (facebook.com/infosofttechnology, Buffer channel `6b29f16801be4a856ca9a903`, connected 2026-12-21).

## Format (since 2026-11-26)
Every brand post is a **12-second vertical video (1080x1920) with light background music**, made with tools/make_reel.py
(headlines/features/photo in POSTS inside tools/gen_illustrated.py; background photos in assets/photos/<brand>/).
**Music (Albert, 2026-12-09):** use light, real royalty-free songs from assets/music/ (chosen by Albert; credits in assets/music/README.md). make_reel.py rotates them automatically (different song per brand per day), cuts 12 s with fades at a quiet volume. Only if assets/music/ has no songs does it fall back to the generated music from tools/music.py. Never add songs that are not royalty-free; Instagram's own music library cannot be added via Buffer.
The same video is published twice:
- as a **Reel** (instagram type reel, shouldShareToFeed true, caption + hashtags, thumbnailOffset 9000) at 10:00 / 10:05 / 10:10 (/ 10:15 for the 4th brand of group A)
- as a **Story** (instagram type story, shouldShareToFeed false, no caption) at 10:30 / 10:35 / 10:40 (/ 10:45)
- as a **Facebook Reel** (since 2026-12-22, Albert): Facebook Page channel, facebook type reel, same caption and video asset, thumbnailOffset 9000, same times as the Instagram Reels (10:00 / 10:05 / 10:10 / 10:15)
**Buffer limit with Facebook:** group B day = 3 IG Reels + 3 IG Stories + 3 FB Reels = 9. Group A day = 4 IG Reels + 4 FB Reels + only 2 IG Stories (Vetario 10:30, Invall 10:35) = 10. Ontexi and Hyrjet get no Instagram Story on group A days, unless the Buffer plan is upgraded beyond 10 scheduled posts.
All automated posts carry the Buffer tag **autopost** (id 6b0720ea08b04d1b69799024). Use only that tag to decide the rotation, so manual posts by Albert are ignored.
Buffer free plan allows 10 scheduled posts at once: one day of group A = 10, group B = 9 (with Facebook Reels since 2026-12-22; see above).
**Schedule only ONE day ahead (since 2026-12-04):** each run schedules tomorrow only, after today's posts have gone out. If tomorrow already has autopost posts, do nothing. Never schedule two days at once.

## Rotation
Two groups, alternating days, at 10:00 America/Vancouver (5 min apart):
- **Group A:** Vetario (10:00), Invall (10:05), Ontexi (10:10), Hyrjet (10:15)
- **Group B:** TapLine (10:00), Winery Suite (10:05), Krehu (10:10)

Each brand therefore posts every 2 days.

## Brand facts (use only these – do not invent features, prices or claims)

### Vetario – Albanian language, Kosovo & Albania
- Online software platform for veterinary clinics in Kosovo and Albania
- Site: vetario.ca
- Topics OK: patient (animal) records, medical history, appointments, invoicing, clients, reports
- No price on posts
- Confirmed by Albert 2026-12-11 (his own post designs in assets/designs/vetario/):
  - In Albanian, for Kosovo and Albania: patients, appointments, invoices, stock (stoku) and reports, + AI (Vetario AI)
  - Vetario AI · staff assistant: ask in Albanian (e.g. today's appointments, unpaid invoices, what is running low in stock); answers only from the clinic's own data
  - SOAP notes by dictation: you dictate, AI writes, you approve
  - Inventory: shows what is running low, what expires soon and how much to order; order list ready for approval
  - Invoices: invoices, payments and debts of every owner, in EUR or Lek
  - Owner report: visits, revenue, debts and most requested services, with a summary from AI
  - Patient card: full history in one place; search by name, phone or microchip
  - OFFER: the first 10 clinics get the AI free for 1 full year (staff assistant, SOAP dictation, inventory, owner report); register by 10 January 2027; valid with an active Vetario Pro subscription. Never mention it after 2027-01-10.

### Invall – Albanian language, Kosovo & Albania
- Business management: invoices, offers, projects, stock, expenses, payments, bank, payroll, VAT (TVSH), reports, client portal, e-signature, online payments
- Invoices/offers sent by email; client can sign offer/acceptance via email
- 14-day free trial
- Site: invall.ca
- Confirmed by Albert 2026-12-11 (his own post designs in assets/designs/invall/):
  - "Kontabilitet me AI për Kosovën"; in Albanian, no contract, no install
  - Price: €24.50/year with AI included (limited offer -50%, from €49); "14 ditë falas · €24.50/vit"
  - AI reads invoices from a photo: supplier, NUI, VAT 8% / 18%, items, straight into the books (Libri i Blerjes), no typing
  - Modules: invoices, offers, projects, stock, expenses, payments, bank, payroll, VAT & ATK, reports, e-signature, AI agent
  - AI agent: ask in plain Albanian (e.g. VAT to pay this month, who owes you over 30 days)
  - EDI assistant: the AI agent checks the books and prepares the VAT declaration figures before you open EDI; you approve and submit
  - Offers signed by the client by email; accepted offer becomes an invoice in one click
  - Payroll: pension trust (5% + 5%) and wage tax calculated automatically, payslips by email, ready for WM/CM
  - For accountants: all client companies in one panel, switch company with one click
  - Getting started: register at invall.ca, add the company (NUI and details), start with the first invoice with AI

### Ontexi – English, Canada
- All-in-one business management platform for Canadian construction businesses
- Includes employee clock in / clock out (time tracking)
- Site: canada.infosofttech.ca
- No other specific features or prices confirmed – beyond clock in/out, keep claims general ("everything you need to run your construction business")

### TapLine – English, Canada
- Brand name is always written "TapLine" (capital T and L), as on the logo
- All-in-one business management platform for breweries in Canada
- Manages everything from staff to production to deliveries
- CA$29/month or CA$290/year
- Site: tapline.ca

### Winery Suite – English, Canada
- All-in-one platform for wineries
- 90-day free trial, then CA$30/month or CA$300/year
- Site: winery.infosofttech.ca

### Krehu – Albanian language, Kosovo & Albania (added 2026-12-04, group B)
- Online booking and business management for barbers and beauty salons (berberë dhe sallone bukurie) in Kosovo and Albania
- Tagline on site: "Klientët rezervojnë vetë. Ti vetëm punon."
- Online booking 24/7: a booking link (krehu.com/s/emri-yt) to share on Instagram, Facebook and WhatsApp; clients choose service, worker and time
- Day calendar: all workers in one view; add walk-ins and phone bookings
- Clients: history, visit count, loyalty points, notes (e.g. hair colour)
- Staff and schedules: each worker's schedule, services and commission %
- Payments and tips: cash or card, in € or lekë
- Reports: income by day, worker and service; commissions; no-shows
- Unlimited bookings, unlimited staff, email confirmation for clients
- Price: Kosovo €24.50 per year; Albania 2.300 L per year (paid once a year)
- 14 days free, no card needed; ready in about 5 minutes
- Site: krehu.com
- Photos: assets/photos/krehu/ (8 Unsplash photos of empty barbershops/salons, added 2026-12-04; credits in CREDITS.md). Rotate like the other brands. ILLUS["krehu"] (phone with booking slots, barber pole, scissors, comb) stays as a fallback.
- Colours (from the Krehu app, 2026-12-04): bg #17130F (dark sidebar), fg #FAF7F2 (cream), accent #B4532A (rust, logo and buttons), tagfg #FAF7F2. Logo: white scissors on a rust rounded square.
- Also confirmed from app screenshots (2026-12-04):
  - Services grouped by category (e.g. Flokë, Mjekër), each with duration and price
  - Booking link can go in the Instagram bio, on Facebook and Google Maps, and be sent on WhatsApp/Viber
  - Salon profile: name, type (e.g. berber), city, phone, address, Instagram, "about" text shown on the booking page, working hours per day
  - Clients with email get an automatic reminder 24 hours before; others can be reminded with one click via WhatsApp or Viber
  - An appointment can be sent via WhatsApp, Viber, SMS or email, rescheduled, cancelled or marked as no-show; record amount paid, tip and method (cash/card), then "Përfundo dhe paguaj"
  - Reports: income, tips, cash/card, completed, online bookings, cancelled/no-shows; by worker (appointments, income, tips, commission); most requested services; by day; filter today/this week/this month/30 days
  - Subscription paid by card via Stripe; remaining trial days are not lost when you activate early
- Confirmed by Albert 2026-12-07 (info sheet; not yet on the krehu.com homepage):
  - For barbers, beauty salons and salons that do both
  - **AI assistant in Albanian, 24/7, for clients:** clients write in the chat, the AI gives free times and prices and makes the booking itself
  - **AI for the owner:** add, cancel and move appointments, change prices, services and staff schedules, get reports, just by writing to it
  - The AI assistant is free for now ("falas për momentin"); never say it is free forever
  - Calendar with month view (squares) and day view; new bookings appear in the calendar immediately
  - Booking page per salon (krehu.com/s/emri-i-sallonit) for the Instagram bio and WhatsApp
  - Automatic email reminder 24 hours before, plus a ready-made message for WhatsApp and Viber
  - Clients: visit history, loyalty points, notes (e.g. hair colour, allergies)
  - Client can cancel the appointment themselves with the link in their email
  - Payments: cash or card, tips, income by staff, service and day
- CTA: "Provoje FALAS 👉 krehu.com"
- Preferred hashtags (pick 6–8): #krehu #berber #barbershop #barber #salonbukurie #salon #prishtina #kosova #tirana #shqiperi #rezervimeonline

### Hyrjet – Albanian language, Kosovo, Albania, North Macedonia, Montenegro & diaspora (added 2026-12-05, group A)
- Maintenance and payment management for residential buildings (pallate), for building administrators and residents
- Tagline on site: "Pallati juaj, në rregull çdo muaj."
- Keeps apartments (banesa), commercial premises (lokale), garages, owners and payments together in one place; less paperwork for the administrator, residents see their own balance
- Ready in three steps ("Gati në tre hapa"): create the building with apartments, premises and garages; set the fee per apartment/premises/garage; add owners and carry over old debts (with period and notes)
- Payments monthly, 3-monthly, 6-monthly or yearly; amounts calculated automatically
- "Fasada e gjallë": every window is an apartment – green = paid, red = debt; payment history per unit
- Resident portal ("Portali i banorit", hyrjet.com/banori): residents see balance and payments on their phone with an access code; summary can be shared on Viber or WhatsApp
- Optional VAT (TVSH), not applied for NGOs; currencies: euro, lek, Macedonian denar, dollar (changeable later in Settings)
- 14 days free, no card needed, nothing to install; first invoice only after the trial
- Price after trial, PER MONTH per unit (period confirmed by Albert 2026-12-05): 1–50 units €0.50/month per apartment or premises, €0.20/month per garage; 51+ units €0.30/month per apartment or premises, €0.15/month per garage
- Operated by Infosoft Technology Inc.
- Site: hyrjet.com
- Confirmed by Albert 2026-12-07 (info sheet; not yet on the hyrjet.com homepage):
  - For administrators of buildings and entrances (pallate dhe hyrje), most of them NGOs (OJQ)
  - Debt is calculated automatically for every unit
  - Resident portal: resident logs in with the apartment code and sees their own debt and payments
  - **AI assistant in Albanian, 24/7, for residents:** tells them their debt and unpaid months; reads photos or PDFs of bank payment slips (fletëpagesa) and lowers the debt immediately (the administrator then confirms); does not accept the same slip twice; sends the administration messages about faults (defekte), complaints and requests
  - **AI assistant for the administrator:** add or remove payments, lock/unlock units, confirm payment slips, debt reports, just by writing to it
  - Residents' messages show as a ✉ mark on the apartment's square in the panel
  - FOBs (door and lift chips): Hyrjet marks them active or locked according to payment and due date, and unlocks them again after payment
  - Payment request with a due date for the whole entrance; reports; optional VAT
  - The AI assistant is free for now ("falas për momentin"); never say it is free forever
- RULES for Hyrjet posts (Albert, 2026-12-07):
  - NEVER say residents pay online or by card in Hyrjet: there is no online payment. The resident pays at the bank and sends the payment slip.
  - NEVER say Hyrjet "opens or closes the doors itself" in every building. Physical FOB locking only works when the building's chip system is connected to Hyrjet. Write e.g. "FOB-at mund të çkyçen automatikisht sipas pagesës".
- CTA: "Provoje FALAS 👉 hyrjet.com"
- Preferred hashtags (pick 6–8): #hyrjet #pallati #ndertesa #administrata #mirembajtja #banesa #prishtina #kosova #tirana #shqiperi
- Colours: Albert's 2026-12-07 sheet lists blue #2335a8, dark blue #1a2780, sand #eadfca, cream #f7f5f0, which differ from the orange hero colours above. Keep the current orange colours in reels until Albert confirms the switch to blue.
- No photos yet: uses the drawn ILLUS["hyrjet"] in the style of the hyrjet.com hero (warm orange apartment block with cream/yellow windows, green "paid" bars, a blue and a brown building beside it, tree, sun, white "paid" and "€ payment" cards), style="illus". Vary it each time (new arrangement, other objects from the building world: stairs, mailboxes, garage door, calendar, receipt). Add Unsplash photos of building exteriors/entrances (no faces, no logos) to assets/photos/hyrjet/ when available.
- Colours (from the hyrjet.com hero, screenshot sent by Albert 2026-12-05): bg #FFEFE1 (cream-peach), fg #3B2A26 (dark brown text), accent #E8553A (orange-red: "në rregull", buttons, "14 ditë falas" pill), tagfg #FFFFFF. Illustration palette: facade #F6A27E→#EE8A68, roof #B65A3E, windows #FFE4A8/#FFD27A, paid green #7BBF6A, door #5A2F25, sun #FFD481, blue building #8CA3D6. Light background like Invall.
- Logos (sent by Albert 2026-12-05) in assets/logos/hyrjet/: hyrjet-logo.png (4 orange rounded squares, the 4th green #3F8F5A with a white check, + "Hyrjet" in dark brown; transparent background – use on light backgrounds), hyrjet-logo-bardhe.png (white squares + white "Hyrjet" with a dark purple #2B1C3F check square on orange #E8553A), hyrjet-ikona-aplikacioni-1024.png (app icon). POSTS["hyrjet"] has logo="hyrjet-logo.png", so the reel shows the real logo instead of dot + name (any brand can use logo="<file>" from assets/logos/<brand>/).

### InfoSoft Technology Inc. (company blog) – English – BLOG ONLY (added 2026-12-07; never Instagram unless Albert says so)
- Name is written "InfoSoft Technology Inc." (capital S), as on infosofttech.ca; the company that built and operates all the platforms below and keeps developing new ones
- Hero on site: "Technology that makes business feel simpler." / "We build practical platforms, custom software, websites and media tools for businesses ready to work smarter and serve people better."
- Portfolio: "Explore the InfoSoft products by the problem they solve. Each platform has its own focused experience, while all carry the same practical, business-first approach."
- 01 Run the business ("Connected tools for business finance, projects and everyday operations"): INVALL (Kosovo business management), AutoService (auto service management: work orders, appointments, vehicles, photo inspections, invoicing, parts, mechanics), Ontexi Canada (construction: projects, estimates, changes, field work, client approvals for Canadian contractors), Ontexi (operations platform for U.S. contractors), DealBridge (workspace for mortgage brokers, borrowers and referral partners), Vetario (veterinary clinics), Hyrjet (building maintenance for Kosovo and Albania)
- 02 Welcome every guest ("Better guest relationships for barbershops, hospitality venues and wineries"): Barberos (barbershop bookings, live walk-in queue, loyalty, gift cards), Barberos Chile (barberías in Chile), Krehu (barbers and beauty salons in Kosovo and Albania), TapLine, Winery Suite
- 03 Make the work visible ("Digital experiences and media that help businesses communicate with clarity"): VideoEdit (guided path from uploaded footage to a polished video), PlayOnRadio (scheduling and broadcasting for professional radio stations, playonradio.com)
- Services (site footer and menu): custom software, web, mobile, video, business platforms; "Custom work", "How we work", "Start a project"
- Site: infosofttech.ca. Articles are for business owners in general: practical tech advice (choosing software, going digital, custom vs ready-made, websites, video). No customer names, numbers, prices or claims beyond these lines. Product facts for Vetario, Invall, Ontexi, TapLine, Winery Suite, Krehu, Hyrjet, EliRin come from their own sections above.

### EliRin – English – BLOG ONLY (not part of the Instagram rotation; never make Instagram posts for EliRin)
(Updated 2027-01-01, approved by Albert. EliRin is live since January 1, 2027.)
- Name: always written "EliRin" (capital E and R). Folder, `brand:` and file names stay lowercase `elirin`.
- NEVER write "small business" or "small businesses". Write "business owners", "every business" or "your business".
- AI marketing platform for business owners and marketing agencies, from InfoSoft Technology Inc. in Kelowna, BC
- What it does: creates social posts, product photos, Reels and short videos with AI, and publishes or schedules them to Facebook and Instagram
- Brand Brain: the business describes itself once (brand voice, offer, customers), and the content starts from it. Industry Brain: knowledge for the type of business
- AI Visibility: checks how ChatGPT, Gemini and Claude answer when people ask about businesses like the customer's, and shows whether it is mentioned. Never promise that EliRin makes AI recommend a business
- Calendar (scheduling), Results (what worked), Credits. Agencies can manage several client businesses
- "Canadian-owned" is allowed; never "Made in Canada"
- AI-generated content is labelled as AI
- Site: elirin.ca. Call to action: "Start at elirin.ca"
- No prices, offers or credit numbers, no "free", "free trial" or "start free" (EliRin has no free plan). No customer names, numbers or results
- Do not claim TikTok, Google Business, LinkedIn, YouTube or X publishing (not launched yet)
- Do not use internal words such as AI Spend Guard, Approval Center, Client Workspaces or Creative Studio

## Rules for Krehu and Hyrjet posts (Albert, 2026-12-07)
- Language: Albanian. Tone: simple, friendly, few emoji, short sentences.
- Never invent prices, discounts, customer numbers or testimonials.
- Every post ends with "Provoje FALAS" and the site link (or "linku në bio").
- Support contact (if needed): support@infosofttech.ca

## Ready designs (Albert, 2026-12-11): Vetario and Invall
- Albert made finished square post designs: assets/designs/vetario/ (9 designs, 01–10 without 08) and assets/designs/invall/ (10 designs).
- On each Vetario / Invall day, use the NEXT design in file order whose "Posted:" line in assets/designs/<brand>/captions.md is empty: set `design="<file>.png"` in POSTS (keep the other keys), run make_reel.py as usual (it shows the design whole, on a blurred copy of itself, with music and the CTA), use the caption from captions.md as written, then fill in "Posted: YYYY-MM-DD" and commit it.
- Do not write a new headline/tag/features for these brands while designs remain. The text inside a design must not be changed.
- Skip vetario 02-oferta-ai.png if the post date is after 2027-01-10.
- When all designs of a brand are posted, remove `design=` from POSTS and go back to photo reels.

## Images (since 2026-11-28: real photos, not drawings)
- Each reel uses a REAL PHOTO from assets/photos/<brand>/ as a full-screen background (slow zoom), with a dark/light shade in the brand colour so text stays readable. Set `photo="<file>.jpg"` in POSTS (tools/gen_illustrated.py); make_reel.py does the rest. ILLUS (drawn SVG) is only a fallback if a brand has no photos (`style="illus"`).
- Rotate photos: never reuse the photo from that brand's previous post; cycle through the folder.
- Photos were chosen by Albert from Unsplash (Unsplash License); credits in assets/photos/CREDITS.md. Only add new photos that have no recognisable faces and no logos of other companies, and add them to CREDITS.md.
- Invall has only 3 photos so far – more welcome (office desk, invoices, documents – no faces).
- Keep each brand's colours consistent; vary headline, tag line and features each time
- Save to posts/YYYY-MM-DD/<brand>.mp4, push to main, then use
  https://raw.githubusercontent.com/AlbertClaudi/infosoft-social/main/posts/YYYY-MM-DD/<brand>.mp4
- Check frames of every video (1.5s, 4.5s, 9s) before scheduling: no overlapping text, photo visible, CTA readable
- Square 1080x1080 version (feed/Facebook, on request only): python3 tools/make_square.py <brand> <out_dir>
