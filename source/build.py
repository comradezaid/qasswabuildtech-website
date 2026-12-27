#!/usr/bin/env python3
"""Qasswa Buildtech static site builder (v2).
Edit the PROJECTS data below, then run:  python3 build.py
Output is written to ../qasswa-website/
"""
import os, json, html, datetime, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog_posts import POSTS
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "qasswa-website"))
SITE = "https://qasswabuildtech.com"
IMG = ROOT + "/assets/img/"
VER = "38"

PHONE1, PHONE1_T = "+91 95574 02520", "+919557402520"
PHONE2, PHONE2_T = "+91 78955 41126", "+917895541126"
REVIEWS_URL = "https://share.google/4MzAjgniCwEslHEZk"
EMAIL = "info@qasswabuildtech.com"
WA = "https://wa.me/917895541126?text=" + "Hello%20Qasswa%20Buildtech%2C%20I%27d%20like%20to%20know%20more%20about%20your%20projects."
ADDRESS = "A2, First Floor, Paragon Plaza, Opp. M.Y. Hospital, Anoopshahr Road, near FM Tower, Aligarh"
FB = "https://www.facebook.com/share/19kSMR8w7e/"
IG = "https://www.instagram.com/qasswabuildtech/"
def gmap(q): return "https://maps.google.com/maps?q=" + q.replace(" ", "%20").replace(",", "%2C") + "&t=m&z=14&output=embed"
OFFICE_MAP = gmap("Paragon Plaza, Anoopshahr Road, near FM Tower, Aligarh")

# ---------------------------------------------------------------- icons
def svg(p, fill=False, sw="1.6"):
    if fill: return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{p}</svg>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I = {
 "phone": svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
 "mail": svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>'),
 "pin": svg('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'),
 "wa": svg('<path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 0 1 2.2 12C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9a9.7 9.7 0 0 1 2.9 6.9c0 5.4-4.4 9.8-9.8 9.8zm8.4-18.2A11.8 11.8 0 0 0 12 0C5.5 0 .2 5.3.2 11.9c0 2.1.5 4.1 1.6 5.9L0 24l6.3-1.7c1.7 1 3.7 1.4 5.7 1.4 6.5 0 11.9-5.3 11.9-11.9 0-3.2-1.2-6.2-3.5-8.4z"/>', True),
 "fb": svg('<path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.3 2 10.3 3.5 10.3 6v2H8v3h2.3v11H14V11h2.7l.4-3H14z"/>', True),
 "ig": svg('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>', sw="1.8"),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>', sw="1.8"),
 "down": svg('<path d="m6 9 6 6 6-6"/>', sw="2"),
 "close": svg('<path d="M18 6 6 18M6 6l12 12"/>', sw="1.8"),
 "download": svg('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>', sw="1.8"),
 "grid": svg('<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>'),
 "building": svg('<path d="M3 21h18M5 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M15 21V10h3a2 2 0 0 1 2 2v9"/><path d="M8 7h2M8 11h2M8 15h2"/>'),
 "bed": svg('<path d="M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8M2 17h20M6 10V7a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v3"/>'),
 "area": svg('<path d="M3 3h6M3 3v6M21 3h-6M21 3v6M3 21h6M3 21v-6M21 21h-6M21 21v-6"/><rect x="8" y="8" width="8" height="8" rx="1"/>'),
 "layers": svg('<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 12 10 5 10-5M2 17l10 5 10-5"/>'),
 "shield": svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
 "lift": svg('<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M12 2v20M8 9l-1.5 2h3zM16 13l1.5-2h-3z"/>'),
 "cart": svg('<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.4a2 2 0 0 0 2 1.6h7.6a2 2 0 0 0 2-1.5L21 8H6"/>'),
 "gate": svg('<path d="M3 21V8l9-5 9 5v13"/><path d="M7 21v-8h10v8M10 13v8M14 13v8"/>'),
 "sun": svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
 "leaf": svg('<path d="M11 20A7 7 0 0 1 4 13c0-6 6-10 16-10 0 10-4 17-9 17z"/><path d="M4 21c3-6 7-9 12-11"/>'),
 "door": svg('<path d="M3 21h18M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17"/><circle cx="14.5" cy="12" r=".8" fill="currentColor"/>'),
 "home": svg('<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>'),
 "road": svg('<path d="M4 21 8 3M20 21 16 3M12 5v2M12 11v2M12 17v2"/>'),
 "eye": svg('<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8S1 12 1 12z"/><circle cx="12" cy="12" r="3"/>'),
 "chart": svg('<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-6"/><path d="M15 8h5v5"/>'),
 "megaphone": svg('<path d="M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M16 8a5 5 0 0 1 0 8M19 5a9 9 0 0 1 0 14"/>'),
 "key": svg('<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3M17 6l3 3M14 9l2 2"/>'),
 "compass": svg('<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>'),
 "hand": svg('<path d="M11 14h2a2 2 0 0 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 16"/><path d="m7 20 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.8-2.8l-4.2 3.9"/><path d="m2 15 6 6"/>'),
 "hospital": svg('<path d="M3 21h18M5 21V7l7-4 7 4v14"/><path d="M12 9v6M9 12h6"/>'),
 "school": svg('<path d="m22 10-10-5-10 5 10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>'),
 "train": svg('<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l-2-4M15 21l2-4"/><circle cx="9" cy="14" r=".8" fill="currentColor"/><circle cx="15" cy="14" r=".8" fill="currentColor"/>'),
 "store": svg('<path d="M3 9 5 3h14l2 6M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0zM5 13v8h14v-8"/>'),
 "calc": svg('<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h8"/>'),
 "rupee": svg('<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3c6.7 0 6.7-10 0-10"/>'),
 "fire": svg('<path d="M12 22a7 7 0 0 0 7-7c0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-3 2-5 5-5 8a7 7 0 0 0 7 7z"/>'),
 "cctv": svg('<path d="M3 8l13-4 2 6-13 4z"/><path d="M16 11l3 2v4M5 14v6M3 20h4"/>'),
 "mosque": svg('<path d="M4 21V11a8 8 0 0 1 16 0v10z"/><path d="M12 3V1M9 21v-5a3 3 0 0 1 6 0v5M2 21h20"/>'),
 "water": svg('<path d="M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z"/>'),
 "bolt": svg('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>'),
 "bank": svg('<path d="M3 10h18L12 3zM5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/>'),
 "car": svg('<path d="M5 17h14M5 17a2 2 0 1 0 4 0M15 17a2 2 0 1 0 4 0M3 17v-5l2-5h14l2 5v5"/><path d="M3 12h18"/>'),
 "tv": svg('<rect x="2" y="5" width="20" height="13" rx="2"/><path d="M8 21h8"/>'),
 "intercom": svg('<rect x="6" y="2" width="12" height="20" rx="2"/><circle cx="12" cy="8" r="2"/><path d="M9 14h6M9 17h6"/>'),
 "status": svg('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
}
def e(s): return html.escape(str(s), quote=True)

# ---------------------------------------------------------------- images
def dims(name, w=1080):
    return Image.open(f"{IMG}{name}-{w}.webp").size
def img(name, alt, sizes="100vw", cls="", eager=False, extra=""):
    w1, h1 = dims(name, 1080); w0, _ = dims(name, 640)
    srcset = f"/assets/img/{name}-640.webp {w0}w, /assets/img/{name}-1080.webp {w1}w"
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="/assets/img/{name}-1080.webp" srcset="{srcset}" sizes="{sizes}" width="{w1}" height="{h1}" alt="{e(alt)}" {load}{extra}>'

# =========================================================================
#  PROJECT DATA — edit here to add details, prices, brochures, photos
# =========================================================================
PROJECTS = [
 {
  "slug": "aligarh-luxury-apartment", "name": "Aligarh Luxury Apartment",
  "tagline": "3 & 4 BHK luxurious flats",
  "status": "Ongoing", "tags": "ongoing apartment", "type": "Luxury apartments",
  "area_label": "Manzoorgarhi Road, Aligarh",
  "developer": ("Agile Builders & Developers", "AB", "Aligarh Luxury Apartment is the flagship project of Agile Builders & Developers, whose motto is to create value with quality construction. Their office is on Qila Road, Barola Bye Pass, Aligarh."),
  "price": "₹50 Lakh", "price_note": "Interest-free instalments available. 5% discount on full cash payment. Call for the full price list.",
  "cover": "ala-night", "cover_alt": "Aligarh Luxury Apartment building at night, Manzoorgarhi Road, Aligarh",
  "card_img": "ala-day",
  "gallery": [("ala-night", "Night view"), ("ala-day", "Day view"), ("ala-bedroom", "Bedroom (interior concept)"), ("ala-kitchen", "Kitchen (interior concept)"),
              ("ala-bathroom", "Bathroom (interior concept)"), ("ala-bedroom-2", "Master bedroom (interior concept)"), ("ala-kitchen-2", "Modular kitchen (interior concept)"),
              ("ala-typical-floor", "Typical floor plan"), ("ala-parking", "Ground floor parking plan")],
  "card": [("Config", "3 & 4 BHK"), ("Area", "1,506–1,845 sq ft"), ("Approval", "ADA")],
  "snapshot": [("status", "Status", "Ongoing"), ("bed", "Configuration", "3 & 4 BHK"), ("area", "Unit sizes", "1,506 – 1,845 sq ft"),
               ("shield", "Approval", "ADA approved"), ("hand", "Developer", "Agile Builders & Developers"), ("pin", "Location", "Manzoorgarhi Road")],
  "overview": [
   "Aligarh Luxury Apartment is a life beyond luxury: not just a residence, but a home of grandeur and distinctive style. With striking architecture and outstanding craftsmanship, it is truly a home like no other.",
   "It is the flagship project of Agile Builders & Developers, located opposite Palm Green Duplex on Manzoorgarhi Road, Aligarh. Every detail is designed for an elevated living experience: timeless elegance, refined class and uncompromising quality.",
   "Nestled amid greenery, it offers a peaceful retreat from the city's chaos while keeping you connected to its vibrant core. Each apartment has expansive living, dining and entertaining areas, with teakwood-finished doors, super-sliding powder-coated aluminium windows, superior digital flooring and premium fixtures. Every room is flooded with natural light for a refreshing, tranquil lifestyle.",
  ],
  "info": [("Project type", "Luxury apartments"), ("Configurations", "4 BHK · 3 BHK (two layouts)"), ("Approval", "Aligarh Development Authority (ADA) approved"),
           ("Site address", "Opp. Palm Green Duplex, Manzoorgarhi Road, Aligarh 202001"), ("Developer", "Agile Builders & Developers"), ("Qasswa's role", "Promoter")],
  "amenities": [
   ("Building & comfort", [("lift", "Branded 10-person lift with 24-hr power backup"), ("bolt", "Dedicated transformer"), ("water", "Continuous water supply"),
                           ("car", "Covered ground-floor parking"), ("home", "Semi-modular kitchen"), ("door", "Semi-modular bathrooms")]),
   ("Safety & security", [("shield", "Round-the-clock security staff"), ("cctv", "CCTV coverage"), ("fire", "Fire-fighting equipment"), ("intercom", "Intercom in the society")]),
   ("Community & nearby", [("mosque", "Masjid within the society"), ("hospital", "Hospital within walking distance"), ("cart", "Supermarket within walking distance"),
                           ("school", "Major schools within 1 km"), ("bank", "Bank finance facilities")]),
   ("Extra features", [("tv", "Wall LED panel in every flat"), ("door", "One Paramount bathroom in every flat"), ("bolt", "Generator backup for common facilities")]),
  ],
  "plans": [("ala-plan-4bhk", "4 BHK · 1,845 sq ft", "4 bed · 3 toilets · wide balcony"),
            ("ala-plan-3bhk-1633", "3 BHK · 1,633 sq ft", "3 bed · 2 toilets · 2 stores"),
            ("ala-plan-3bhk-1506", "3 BHK · 1,506 sq ft", "3 bed · 3 toilets · 2 balconies"),
            ("ala-typical-floor", "Typical floor plan", "Lift, stairs and 8'-9\" wide passage")],
  "plans_wide": True,
  "plan_note": "4 BHK (1,845 sq ft): 4 bedrooms, drawing room, lobby, kitchen, 3 toilets, dressing area, store and a wide balcony. 3 BHK (1,633 sq ft): 3 bedrooms, drawing room, lobby, kitchen, 2 toilets, 2 stores and a wide balcony. 3 BHK (1,506 sq ft): 3 bedrooms, drawing room, lobby, kitchen, 3 toilets, 2 dressing areas and 2 wide balconies.",
  "specs": [
   ("Structure & finishes", [("Foundation & structure", "Earthquake-resistant RCC framed structure"), ("Internal & ceiling plaster", "Lime finish or smooth finish"),
     ("External plaster", "Sponge or rough weather finish"), ("Main door", "Modular door with mortise lock"), ("Internal doors", "Hardwood frame with teakwood polished finish"),
     ("Windows", "Wooden / UPVC / aluminium with float glass"), ("POP work", "POP in all covered areas; false ceiling in drawing room and lobby")]),
   ("Flooring", [("Living & dining", "Vitrified tiles"), ("Bedrooms", "Vitrified tiles"), ("Kitchen", "Ceramic tiles; granite platform with 2 ft ceramic tile dado and steel sink"),
     ("Toilets & balconies", "Anti-skid ceramic tiles"), ("Common areas", "Marble / ceramic tiles"), ("Staircase", "Marble / Kota marble"),
     ("Staircase handrail", "SS / MS railing"), ("Balcony railing", "SS railing with toughened glass")]),
   ("Electrical & plumbing", [("Wiring", "Concealed PVC conduits with copper wiring"), ("Switches", "Anchor Roma or equivalent modular switches"),
     ("Power points", "Sufficient points in each unit; AC points in bedrooms and drawing room"), ("Backup", "Generator for lift, staircase and water pumps"),
     ("Plumbing", "CPVC pipe fittings, concealed stop cock in each toilet"), ("Sanitaryware", "Cera or equivalent branded fittings, EWC with flush tank")]),
  ],
  "specs_note": "",
  "payment": [("At the time of booking", "30%"), ("After 2 months", "10%"), ("After 4 months", "10%"), ("After 6 months", "15%"),
              ("After 8 months", "10%"), ("After 10 months", "10%"), ("After 12 months", "10%"), ("At the time of possession", "5%")],
  "payment_notes": ["5% discount on total cash payment.", "GST at 5% is extra.", "5% extra is charged on late payment.",
                    "Possession is given only after full and final payment.", "On cancellation, 10% of the amount received is deducted and the balance is paid after the project is completed."],
  "location_text": "The project is opposite Palm Green Duplex on Manzoorgarhi Road, off the Anoopshahr Road near the flyover and Al-Barkaat School. It sits in one of Aligarh's sought-after neighbourhoods, surrounded by greenery yet with quick access to all parts of the city.",
  "nearby": [("hospital", "Hospital", "Walking distance"), ("store", "Supermarket", "Walking distance"), ("school", "Major schools", "Within 1 km"), ("road", "Petrol pump", "1 km")],
  "map_img": ("ala-location-payment", "Location map and payment plan from the brochure"),
  "map_q": "Manzoorgarhi Road, Aligarh",
  "brochure": ("/assets/docs/Aligarh-Luxury-Apartment-Brochure.pdf", "5.3 MB"),
  "faqs": [
   ("What sizes are available at Aligarh Luxury Apartment?", "A 4 BHK of 1,845 sq ft and two 3 BHK layouts of 1,633 sq ft and 1,506 sq ft."),
   ("Is the project approved?", "Yes. Aligarh Luxury Apartment is approved by the Aligarh Development Authority (ADA)."),
   ("What is the payment plan?", "Interest-free instalments: 30% at booking, then instalments of 10–15% every 2 months, and 5% at possession. There's a 5% discount on full cash payment; GST at 5% is extra."),
   ("Is parking available?", "Yes. Covered parking for residents is provided on the ground floor."),
   ("Can I visit the site?", "Yes. Send an enquiry or call us and we'll arrange a visit to the site on Manzoorgarhi Road."),
  ],
 },
 {
  "slug": "skyview", "name": "SkyView",
  "tagline": "3 & 4 BHK apartments · Extension of your dreams",
  "status": "Ongoing", "tags": "ongoing apartment", "type": "Residential apartments",
  "area_label": "Near Monarch Apartment, Aligarh",
  "developer": ("Five Star Infra Build", "5★", "Five Star Infra Build is not new to construction, with many completed projects in Aligarh: Square Tower and Landmark Mall on Marris Road, Great Shopping Mall on Ramghat Road, Silver Apartment, Urban Heights, Amir Nisha Tower, Azra Tower, Al Barah Tower, Shifat Residency and Shaheen Plaza. The group is also in the cold storage business. SkyView is its new residential venture."),
  "price": "₹48 Lakh", "price_note": "Interest-free instalments available. Call for the full price list and available flats.",
  "cover": "sky-night", "cover_alt": "SkyView apartment towers at night, near Monarch Apartment, Aligarh",
  "card_img": "sky-day",
  "gallery": [("sky-day", "SkyView elevation"), ("sky-night", "Night view"), ("sky-front", "Front view"), ("sky-street", "Street-level shops and entrance"),
              ("sky-cluster-ground", "Cluster plan and ground floor plan")],
  "card": [("Config", "3 & 4 BHK"), ("Area", "1,381–2,354 sq ft"), ("Approval", "ADA")],
  "snapshot": [("status", "Status", "Ongoing"), ("bed", "Configuration", "3 & 4 BHK"), ("area", "Covered area", "1,381 – 2,354 sq ft"),
               ("layers", "Flat types", "7 layouts"), ("shield", "Approval", "ADA approved"), ("hand", "Developer", "Five Star Infra Build")],
  "overview": [
   "SkyView offers a variety of 3 & 4 BHK apartments: a unique construction designed with great emphasis on aesthetics to accommodate your dreams.",
   "Every apartment is well designed and well ventilated, with plenty of natural light and a scenic view of the soothing surroundings. At SkyView, every layout has been worked on meticulously to maximise space for residents and give a feeling of largeness.",
   "Walk into iconic lifestyle homes and enjoy an enriched life at SkyView, a place you will love to live.",
  ],
  "info": [("Project type", "Residential apartments with ground-floor shops"), ("Configurations", "3 BHK (5 layouts) · 4 BHK (2 layouts)"),
           ("Approval", "Aligarh Development Authority (ADA) approved"), ("Address", "Near Monarch Apartment, Delhi Bypass Road, Aligarh"),
           ("Frontage", "72 ft wide bypass road"), ("Developer", "Five Star Infra Build"), ("Qasswa's role", "Promoter")],
  "amenities": [
   ("Building & comfort", [("lift", "Two lifts with power backup"), ("car", "Basement parking"), ("water", "24-hr water from the society's own bore well"),
                           ("bolt", "Power backup for essential & common areas"), ("bolt", "Inverter for common areas")]),
   ("Safety & security", [("cctv", "24-hr security with CCTV cameras"), ("fire", "Fire-fighting facility"), ("intercom", "Intercom facility"), ("shield", "Earthquake-resistant structure")]),
   ("Society", [("gate", "Main entrance gate"), ("road", "Internal paver roads"), ("sun", "Street lights"), ("store", "Shops on the ground floor")]),
  ],
  "plans": [("sky-plan-101", "Type 101 · 3 BHK · 1,555 sq ft", "3 bed · 2 toilets · 2 balconies"),
            ("sky-plan-102", "Type 102 · 3 BHK · 1,381 sq ft", "3 bed · 2 toilets · balcony"),
            ("sky-plan-103", "Type 103 · 3 BHK · 1,424 sq ft", "3 bed · 2 toilets · balcony"),
            ("sky-plan-106", "Type 106 · 3 BHK · 1,638 sq ft", "3 bed · 3 toilets · balcony"),
            ("sky-plan-107", "Type 107 · 3 BHK · 1,975 sq ft", "3 bed · 3 toilets · 2 balconies"),
            ("sky-plan-104", "Type 104 · 4 BHK · 2,340 sq ft", "4 bed · 3 toilets · 2 balconies"),
            ("sky-plan-105", "Type 105 · 4 BHK · 2,354 sq ft", "4 bed · 3 toilets · 2 balconies"),
            ("sky-cluster-ground", "Cluster & ground floor plan", "7 flats per floor · shops & parking")],
  "plans_wide": True,
  "plan_note": "Seven flat types, all with a drawing room, dining / lobby, open kitchen and store room. Areas shown are covered areas.",
  "specs": [
   ("Structure & finishes", [("Super structure", "Earthquake-resistant RCC frame structure"), ("External facade", "Exterior in superior paint finish"),
     ("Inside walls", "Plastic paint"), ("Main door", "Wooden board of ISI standard quality"),
     ("Doors & windows", "Sliding anodised / UPVC frames with plain or tinted float glass and mosquito mesh on all windows")]),
   ("Flooring, kitchen & toilets", [("Flooring", "Vitrified tiles in drawing, dining, bedrooms and kitchen; anti-skid ceramic tiles in toilets and balconies"),
     ("Kitchen", "Granite-top working platform, single-bowl stainless steel sink, ceramic glazed tiles 2 ft above the platform"),
     ("Toilets", "Anti-skid ceramic floor tiles; ceramic wall tiles up to 7 ft height")]),
   ("Electrical", [("Wiring", "Copper wiring in concealed PVC conduits"), ("Points", "Sufficient light and power points; TV points in living room and all bedrooms")]),
  ],
  "specs_note": "",
  "location_text": "SkyView is near Monarch Apartment on the Delhi Bypass Road, Aligarh, facing a 72 ft wide bypass road. It's close to FM Tower and Al-Barkat on the Anoopshahr Road side, with easy access to Patwari Ka Nagla, the Riding Club and the university area.",
  "nearby": [], "map_img": ("sky-location", "SkyView location map from the brochure"),
  "map_q": "Monarch Apartment, Aligarh",
  "brochure": ("/assets/docs/SkyView-Brochure.pdf", "3.4 MB"),
  "faqs": [
   ("What flat sizes are available at SkyView?", "Seven layouts: 3 BHK flats of 1,381, 1,424, 1,555, 1,638 and 1,975 sq ft, and 4 BHK flats of 2,340 and 2,354 sq ft (covered area)."),
   ("Is SkyView approved?", "Yes. SkyView is approved by the Aligarh Development Authority (ADA)."),
   ("Who is the developer?", "Five Star Infra Build, the developer of several completed projects in Aligarh such as Square Tower, Landmark Mall and Urban Heights. Qasswa Buildtech is the promoter."),
   ("Is there parking?", "Yes. SkyView has basement parking, and the ground floor has parking space alongside shops."),
   ("Can I visit the site?", "Yes. Send an enquiry or call us and we'll arrange a visit to SkyView near Monarch Apartment."),
  ],
 },
 {
  "slug": "aster-villas", "name": "Aster Villas",
  "tagline": "33 luxury villas of about 200 sq yards",
  "status": "Ongoing", "tags": "ongoing duplex", "type": "Luxury villas",
  "area_label": "Delhi Bypass Road, Manjoor Garhi, Aligarh", "developer": None,
  "price": "₹1 Cr", "price_note": "Interest-free instalments available. Call for the full price list and villa availability.",
  "cover": "aster-render-1", "cover_alt": "Aster Villas: double-storey luxury villa elevation",
  "card_img": "aster-render-4",
  "gallery": [("aster-render-1", "Villa elevation"), ("aster-render-4", "Street view with private gate and parking"), ("aster-render-2", "First-floor sit-out balcony"),
              ("aster-render-3", "Side passage and garden"), ("aster-layout", "Layout plan: 33 villas"), ("aster-plan-ground", "Ground floor plan"), ("aster-plan-first", "First floor plan")],
  "card": [("Plot", "~200 sq yd"), ("Type", "Villa"), ("Units", "33")],
  "snapshot": [("status", "Status", "Ongoing"), ("area", "Plot size", "~200 sq yards"), ("bed", "Bedrooms", "4 (2 per floor)"),
               ("layers", "Plan", "33 villas"), ("pin", "Location", "Delhi Bypass Road")],
  "overview": [
   "Aster Villas is a gated community of 33 double-storey luxury villas on the Delhi Bypass Road, near Manjoor Garhi, Aligarh. Each villa sits on a plot of about 200 sq yards.",
   "The villas are planned for families who want their own front door: covered parking and a front lawn at the entrance, four bedrooms across two floors, a private backyard, a large terrace with a barbecue area and a sit-out balcony. The layout plan also keeps land aside for a park and a mosque as a future development.",
  ],
  "info": [("Project type", "Luxury villas (double-storey)"), ("Plot size", "About 200 sq yards per villa"), ("Plan", "33 villas"),
           ("Future development", "Park + mosque, 35,164 sq ft (3,907 sq yards)"), ("Location", "Delhi Bypass Road, Manjoor Garhi, Aligarh"), ("Qasswa's role", "Promoter")],
  "amenities": [("Inside the villa", [("car", "Covered parking at the entrance"), ("leaf", "Front lawn and private backyard"), ("bed", "4 bedrooms with dressing areas"), ("sun", "Terrace with barbecue area"), ("door", "Sit-out balcony on the first floor")]),
                ("Community", [("gate", "Gated villa community"), ("road", "Planned internal roads"), ("leaf", "Landscaped green belts"), ("mosque", "Park and mosque planned")])],
  "plans": [("aster-plan-ground", "Ground floor", "Parking, drawing room, kitchen & dining, 2 bedrooms"), ("aster-plan-first", "First floor", "Living area, 2 bedrooms, terrace & sit-out balcony"), ("aster-layout", "Layout plan", "33 villas, internal roads, future park + mosque")],
  "plan_note": "Room sizes as marked on the plans: ground floor – drawing room 15'7\" × 12'0\", kitchen & dining 16'0\" × 9'6\", master bedroom 14'6\" × 12'0\", bedroom 14'0\" × 12'0\", parking 16'6\" × 11'5\". First floor – terrace 19'5\" × 13'8\", living area 15'7\" × 9'0\", bedrooms 14'0\" × 12'0\" and 15'7\" × 12'0\", sit-out balcony 16'0\" × 9'0\". Plans are indicative.",
  "specs": [], "specs_note": "",
  "location_text": "Aster Villas is on the Delhi Bypass Road, near Manjoor Garhi, Aligarh, the same growing corridor as SkyView and Aligarh Luxury Apartment.",
  "nearby": [], "map_img": None, "map_q": "Manjoor Garhi, Delhi Bypass Road, Aligarh",
  "brochure": None,
  "faqs": [
   ("What is the plot size of each villa?", "About 200 sq yards per villa."),
   ("How many villas are planned?", "33 villas, as shown on the layout plan."),
   ("How many bedrooms does a villa have?", "Four: two on the ground floor (including the master bedroom) and two on the first floor."),
   ("Where is Aster Villas?", "On the Delhi Bypass Road, near Manjoor Garhi, Aligarh."),
   ("What is the price?", "Aster Villas start from about ₹1 Cr. Call or WhatsApp us for the full price list and villa availability."),
  ],
 },
 {
  "slug": "al-bilal-heights", "name": "Al Bilal Heights",
  "tagline": "Premium 4 BHK residences in a gated society",
  "status": "Ongoing", "progress": 90, "role": "partner", "tags": "ongoing apartment", "type": "Residential apartments",
  "area_label": "Baraula Bypass, Aligarh",
  "developer": None,
  "price": "₹65 Lakh", "price_note": "Interest-free instalments available. Call for the full price list and available floors.",
  "cover": "al-bilal-elevation", "cover_alt": "Al Bilal Heights residential building elevation on Baraula Bypass, Aligarh",
  "gallery": [("al-bilal-elevation", "Building elevation"), ("al-bilal-street", "View from the road"), ("al-bilal-living", "Living room (interior concept)"),
              ("al-bilal-bedroom", "Bedroom (interior concept)"), ("al-bilal-kitchen", "Modular kitchen (interior concept)"), ("al-bilal-living-2", "Lounge and dining (interior concept)"),
              ("al-bilal-3d-plan", "3D view of the 4 BHK layout"), ("al-bilal-floor-plan", "4 BHK floor plan")],
  "card": [("Config", "4 BHK"), ("Area", "2,050 sq ft"), ("Built", "90%")],
  "snapshot": [("status", "Construction", "90% complete"), ("bed", "Configuration", "4 BHK"), ("area", "Covered area", "2,050 sq ft"),
               ("layers", "Super area", "2,250 sq ft (approx.)"), ("building", "Floors", "7"), ("pin", "Location", "Baraula Bypass")],
  "overview": [
   "Al Bilal Heights is on the verge of completion: construction is around 90% complete. It's the project where Qasswa Buildtech is a partner and investor, not only a promoter.",
   "If an affluent lifestyle without compromising on space is your priority, Al Bilal Heights is the home for you. The elevation and grandeur make a strong first impression, and the spacious layout and thoughtfully planned features impress you further.",
   "It's an aesthetically designed gated community of 2-side open apartments with uninterrupted views, with only 6 apartments per floor, a grand entrance lobby, a high-speed lift and 3-tier security. It gives you the best of both worlds: Greater Aligarh and a grand new lifestyle.",
  ],
  "info": [("Project type", "Residential apartments"), ("Configuration", "4 BHK only"), ("Society", "Gated community, 6 apartments per floor"),
           ("Construction", "About 90% complete"), ("Qasswa's role", "Partner & investor"), ("Location", "Baraula Bypass, Aligarh")],
  "amenities": [
   ("Comfort & convenience", [("lift", "High-speed lift"), ("door", "Grand entrance lobby"), ("store", "Supermarket"), ("bolt", "Gym"), ("sun", "2-side open apartments"), ("eye", "Uninterrupted views")]),
   ("Safety & privacy", [("shield", "3-tier security"), ("gate", "Gated community"), ("building", "Only 6 apartments per floor")]),
  ],
  "plans": [("al-bilal-floor-plan", "4 BHK floor plan", "2,050 sq ft covered · 2,250 sq ft super"), ("al-bilal-3d-plan", "4 BHK 3D layout", "4 bedrooms · 3 balconies")],
  "plan_note": "Al Bilal Heights now offers 4 BHK homes only. Each has 4 bedrooms, a drawing room, dining room, family lounge, kitchen, 4 toilets & washrooms, a store / dressing room and 3 balconies. Covered area 2,050 sq ft (approx.); super area 2,250 sq ft (approx.).",
  "specs": [
   ("Living / dining room", [("Flooring", "Vitrified tiles"), ("Walls", "Oil-bound distemper"), ("Ceiling", "POP cornice"), ("Doors", "Hardwood frames and flush doors finished with paint"), ("Windows / glazing", "Hardwood / CPVC with matching brass fittings"), ("Electricals", "Modular switches and telephone sockets")]),
   ("Master bedroom", [("Flooring", "Vitrified tiles"), ("Walls", "Oil-bound distemper"), ("Ceiling", "POP cornice"), ("Doors", "Hardwood frames and flush doors finished with paint"), ("Windows / glazing", "Hardwood / CPVC with matching fittings"), ("Electricals", "Modular switches and telephone sockets")]),
   ("Kitchen", [("Flooring", "Ceramic tiles"), ("Walls", "Ceramic tiles up to 2 ft above the granite platform"), ("Ceiling", "Oil-bound distemper"), ("Platform", "Pre-polished granite with stainless steel sink"), ("Fittings", "CP fittings"), ("Electricals", "Modular switches")]),
   ("Toilets", [("Flooring", "Ceramic tiles"), ("Walls", "Ceramic / glazed tiles up to 7 ft"), ("Counter", "Wash basin"), ("Sanitary ware", "European-style CP fittings with branded chrome-plated brass fittings"), ("Electricals", "Modular switches")]),
   ("Other rooms", [("Flooring", "Vitrified tiles"), ("Walls", "Oil-bound distemper"), ("Ceiling", "POP cornice"), ("Windows / glazing", "Hardwood / UPVC with matching fittings"), ("Electricals", "Modular switches and telephone sockets")]),
  ],
  "specs_note": "As listed in the Al Bilal Heights brochure.",
  "location_text": "The Baraula Bypass area of Aligarh offers green surroundings and cleaner air, while staying close to the city's landmarks and well connected towards Khurja and Delhi. The site is near Aligarh Qila, Aligarh Muslim University and well-known schools such as Al Barkat School, Ayesha Tarin and Islamic Mission School.",
  "nearby": [("store", "Vegetable market", "1 km"), ("school", "Aligarh Muslim University", "3 km"), ("hospital", "JNMC Medical College & Hospital", "3.5 km"), ("train", "Aligarh railway station", "6 km")],
  "map_img": ("al-bilal-location-map", "Site location key plan for Al Bilal Heights"),
  "map_q": "Baraula Bypass, Aligarh",
  "brochure": ("/assets/docs/Al-Bilal-Heights-Brochure.pdf", "0.9 MB"),
  "faqs": [
   ("How far along is construction?", "Al Bilal Heights is on the verge of completion. Construction is about 90% complete."),
   ("What configuration is available?", "4 BHK apartments only, with a covered area of about 2,050 sq ft and a super area of about 2,250 sq ft."),
   ("What is Qasswa's role in Al Bilal Heights?", "Qasswa Buildtech is a partner and investor in Al Bilal Heights, and your point of contact for bookings and site visits."),
   ("Where exactly is Al Bilal Heights?", "On the Baraula Bypass in Aligarh, about 1 km from the vegetable market, 3 km from AMU, 3.5 km from JNMC and 6 km from the railway station."),
   ("Can I visit the site?", "Of course. Use the enquiry form or call us and we'll schedule a site visit at a time that suits you."),
  ],
 },
 {
  "slug": "cosmos-heights", "name": "Cosmos Heights",
  "tagline": "Spacious 4 BHK residences across 8 floors",
  "card_img": "cosmos-card", "hero_img": "cosmos-card",
  "status": "Ongoing", "tags": "ongoing apartment", "type": "Residential apartments",
  "area_label": "Aligarh", "developer": ("Silver Stone Developers", "SS", "The developer of Cosmos Heights, a residential project designed for families who value spacious living, elegant architecture and a greener environment."),
  "price": "₹70 Lakh", "price_note": "Interest-free instalments available. Call for the full price list and offers.",
  "cover": "cosmos-heights", "cover_alt": "Cosmos Heights 8-floor residential tower in Aligarh",
  "gallery": [("cosmos-card", "Cosmos Heights elevation")],
  "card": [("Config", "4 BHK"), ("Floors", "8"), ("Type", "Apartments")],
  "snapshot": [("status", "Status", "Ongoing"), ("bed", "Configuration", "4 BHK"), ("building", "Building plan", "8 floors"),
               ("hand", "Developer", "Silver Stone Developers"), ("pin", "Location", "Aligarh")],
  "overview": [
   "Discover Cosmos Heights, a thoughtfully designed residential project by Silver Stone Developers, created for families who value spacious living, elegant architecture, comfort and a greener environment.",
   "With spacious 4 BHK residences, open balconies, modern planning and convenient access to everyday essentials, Cosmos Heights brings together contemporary living and family comfort in the heart of Aligarh.",
  ],
  "info": [("Project type", "Residential apartments"), ("Configuration", "4 BHK"), ("Building plan", "8 floors"), ("Developer", "Silver Stone Developers"), ("Qasswa's role", "Promoter")],
  "amenities": [("Living", [("sun", "Open balconies"), ("home", "Modern planning"), ("leaf", "Greener environment"), ("store", "Close to everyday essentials"), ("building", "Elegant architecture")])],
  "plans": [], "plan_note": "", "specs": [], "specs_note": "",
  "location_text": "Cosmos Heights is located in the heart of Aligarh, with convenient access to everyday essentials. Call us for the exact location and a guided site visit.",
  "nearby": [], "map_img": None, "map_q": None,
  "brochure": ("/assets/docs/Qasswa_Buildtech_Brochure.pdf", "3.5 MB"),
  "faqs": [
   ("Who is the developer of Cosmos Heights?", "Cosmos Heights is developed by Silver Stone Developers and promoted by Qasswa Buildtech."),
   ("What homes are available?", "Spacious 4 BHK residences with open balconies, in a building of 8 floors."),
   ("Can I get the brochure?", "Yes. Ask us on WhatsApp or call us and we'll send it to you."),
   ("Can I visit the site?", "Yes. Send an enquiry or call us and we'll arrange a site visit at a convenient time."),
  ],
 },
 {
  "slug": "ashiyana-greens", "name": "Ashiyana Greens Phase-II",
  "tagline": "Modern 4-bedroom duplex homes in Chilkora",
  "status": "Ongoing", "tags": "ongoing duplex", "type": "Duplex homes",
  "area_label": "Chilkora, near Rainbow III, Aligarh", "developer": ("Cicon Infrasolution Pvt. Ltd.", "CI", "The developer of Ashiyana Greens Phase-II, offering thoughtfully planned duplex homes with modern specifications in Aligarh."),
  "price": "₹1.20 Cr", "price_note": "Interest-free instalments available. Call for the full price list and offers.",
  "cover": "ashiyana-gate", "cover_alt": "Entrance gate of Ashiyana Greens Phase-II, Aligarh",
  "gallery": [("ashiyana-gate", "Entrance gate"), ("ashiyana-aerial", "Aerial view of the layout")],
  "card": [("Config", "4 Bed"), ("Type", "Duplex"), ("Layout", "Gated")],
  "card_img": "ashiyana-aerial",
  "snapshot": [("status", "Status", "Ongoing"), ("bed", "Configuration", "4-bedroom duplex"), ("home", "Home type", "Duplex villas"),
               ("hand", "Developer", "Cicon Infrasolution"), ("pin", "Location", "Chilkora, Aligarh")],
  "overview": [
   "Discover modern and spacious duplex homes at Ashiyana Greens Phase-II, located in Chilkora, near Rainbow III, Aligarh.",
   "Developed by Cicon Infrasolution Pvt. Ltd., the project offers thoughtfully planned homes with 4 bedrooms, a drawing room, kitchen, balconies and modern specifications. Experience comfortable living with Ashiyana Greens Phase-II.",
  ],
  "info": [("Project type", "Duplex homes"), ("Configuration", "4 bedrooms, drawing room, kitchen, balconies"), ("Developer", "Cicon Infrasolution Pvt. Ltd."), ("Address", "Behind Iqra Boys School, near Rainbow III, Aligarh 202002"), ("Qasswa's role", "Promoter")],
  "amenities": [("Living", [("bed", "4 bedrooms"), ("door", "Drawing room"), ("sun", "Balconies"), ("home", "Modern specifications")]),
                ("Community", [("gate", "Gated entrance"), ("road", "Planned internal roads"), ("leaf", "Landscaped greens")])],
  "plans": [], "plan_note": "", "specs": [], "specs_note": "",
  "location_text": "Ashiyana Greens Phase-II is in Chilkora, behind Iqra Boys School and near Rainbow III, Aligarh – 202002.",
  "nearby": [], "map_img": None, "map_q": "Chilkora, Aligarh",
  "brochure": ("/assets/docs/Aashiana-Greens-Duplex-Brochure.pdf", "1.7 MB"),
  "faqs": [
   ("What type of homes are in Ashiyana Greens Phase-II?", "Modern duplex homes with 4 bedrooms, a drawing room, kitchen and balconies."),
   ("Where is the project located?", "In Chilkora, behind Iqra Boys School, near Rainbow III, Aligarh – 202002."),
   ("Who is the developer?", "Cicon Infrasolution Pvt. Ltd. The project is promoted by Qasswa Buildtech."),
   ("Can I visit the site?", "Yes. Send an enquiry or call us and we'll arrange a site visit."),
  ],
 },
]
ORDER = ["al-bilal-heights", "cosmos-heights", "ashiyana-greens", "skyview", "aligarh-luxury-apartment", "aster-villas"]  # display order (founder's choice)
PROJECTS.sort(key=lambda p: ORDER.index(p["slug"]))
P = {p["slug"]: p for p in PROJECTS}

SERVICES = [
 ("megaphone", "Marketing & sales", "Specialised marketing and sales strategies that unlock the full potential of your property. We research the market, create compelling campaigns and reach the right buyers."),
 ("key", "Property selection & viewing", "A diverse portfolio of properties, site visits scheduled at your convenience, and expert advice on which home suits you best."),
 ("building", "Residential development", "End-to-end residential development through strategic partnerships, from concept and planning to construction and marketing."),
 ("chart", "Investment advisory", "Tailored insights that help you make sound, profitable property investment decisions while minimising risk."),
]
VALUES = [
 ("compass", "Your dream home, guided", "Share your needs and budget. We'll promptly shortlist residential properties in prime Aligarh locations that fit them."),
 ("shield", "Trusted & ethical", "Transparency, professionalism and ethical practice from your first enquiry to the final decision."),
 ("eye", "Expert, honest advice", "Clear guidance on design, construction quality and property value, so you buy with confidence."),
]
STEPS = [
 ("Tell us what you need", "Share your budget, preferred location and the kind of home you're looking for."),
 ("Get a curated shortlist", "We match you with projects from trusted developers that genuinely fit your needs."),
 ("Visit the site", "Walk through the project with our team at a time that suits you, with no pressure."),
 ("Book with confidence", "We guide you through every step of booking with complete transparency."),
]
HOME_FAQS = [
 ("Where are your projects located?", "Al Bilal Heights is on the Baraula Bypass, Cosmos Heights is in the heart of Aligarh, Ashiyana Greens Phase-II is in Chilkora near Rainbow III, SkyView is near Monarch Apartment on the Delhi Bypass Road, Aligarh Luxury Apartment is on Manzoorgarhi Road opposite Palm Green Duplex, and Aster Villas is on the Delhi Bypass Road near Manjoor Garhi, all in Aligarh."),
 ("What kind of homes do you offer?", "Spacious 4 BHK apartments at Al Bilal Heights and Cosmos Heights, 4-bedroom duplex homes at Ashiyana Greens Phase-II, 3 & 4 BHK flats at SkyView and Aligarh Luxury Apartment, and luxury villas of about 200 sq yards at Aster Villas. We can also help you find plots."),
 ("How do I book a site visit?", "Fill in the enquiry form, message us on WhatsApp or call +91 95574 02520 or +91 78955 41126. We'll schedule a visit at a time that suits you."),
 ("How much do your homes cost?", "Starting prices: SkyView from ₹48 Lakh, Aligarh Luxury Apartment from ₹50 Lakh, Al Bilal Heights from ₹65 Lakh, Cosmos Heights from ₹70 Lakh, Aster Villas from ₹1 Cr and Ashiyana Greens duplexes at ₹1.20 Cr. Prices depend on the unit and floor, so contact us for the full price list. Brochures are available to download on the project pages, or we can send them on WhatsApp."),
 ("Do you offer instalments?", "Yes. Interest-free instalments are available: pay a down payment at booking, then monthly instalments until the project is complete. No interest is charged. Ask us for the exact schedule for your project."),
 ("Do you help property investors?", "Yes. Our investment advisory service gives tailored insights so you can make informed, profitable real estate decisions."),
 ("Where is your office?", ADDRESS + ". You're welcome to visit us."),
]
ORG = {
 "@context": "https://schema.org", "@type": ["RealEstateAgent", "HomeAndConstructionBusiness"], "@id": SITE + "/#org",
 "name": "Qasswa Buildtech Pvt. Ltd.", "legalName": "Qasswa Buildtech Private Limited",
 "alternateName": ["Qasswa Buildtech", "Qasswa BuildTech", "Qasswa Build Tech", "Qaswa Buildtech", "Qasswa Aligarh"],
 "description": "Residential real estate development and consultancy company in Aligarh, specialising in collaboration and development-partnership projects. Offers 3 & 4 BHK flats, duplex homes and villas with interest-free instalments.",
 "slogan": "Client Focused. Results Driven.",
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "10:30", "closes": "20:00"}],
 "priceRange": "₹48 Lakh – ₹1.20 Cr", "currenciesAccepted": "INR",
 "knowsAbout": ["Residential real estate development", "Development partnerships", "Real estate consultancy", "Flats in Aligarh", "Villas in Aligarh", "Duplex homes in Aligarh", "Property in Aligarh", "Real estate investment"],
 "url": SITE + "/", "logo": SITE + "/assets/img/icon-512.png", "image": SITE + "/assets/img/og-share.jpg",
 "telephone": ["+91-9557402520", "+91-7895541126"], "email": EMAIL,
 "address": {"@type": "PostalAddress", "streetAddress": "A2, First Floor, Paragon Plaza, Opp. M.Y. Hospital, Anoopshahr Road, near FM Tower",
             "addressLocality": "Aligarh", "addressRegion": "Uttar Pradesh", "postalCode": "202001", "addressCountry": "IN"},
 "areaServed": [{"@type": "City", "name": "Aligarh"}, {"@type": "AdministrativeArea", "name": "Aligarh district, Uttar Pradesh"}], "sameAs": [FB, IG, REVIEWS_URL],
}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Qasswa Buildtech",
           "alternateName": ["Qasswa Buildtech Pvt. Ltd.", "qasswabuildtech.com"], "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-IN"}
def price_num(t):
    v = float(t.replace("₹", "").split()[0]); return int(v * (10000000 if "Cr" in t else 100000))
NAV = [("Home", "/"), ("About", "/about/"), ("Projects", "/projects/"), ("Services", "/services/"), ("Blog", "/blog/"), ("Contact", "/contact/")]

# ---------------------------------------------------------------- components
def arrow_link(href, text): return f'<a class="arrow-link" href="{href}">{text} <span>{I["arrow"]}</span></a>'

def role_label(p): return "Partner & investor" if p.get("role") == "partner" else "Promoter"
def progress_bar(p, cls=""):
    if not p.get("progress"): return ""
    v = p["progress"]
    return f'<div class="prog {cls}"><div class="prog-h"><span>Construction progress</span><b>{v}%</b></div><div class="prog-bar" role="progressbar" aria-valuenow="{v}" aria-valuemin="0" aria-valuemax="100" aria-label="Construction {v}% complete"><i style="width:{v}%"></i></div><small>On the verge of completion</small></div>'
def chip_status(p):
    if p.get("progress"): return f'<span class="chip chip--gold"><span class="pulse"></span>{e(p["status"])} · {p["progress"]}% built</span>'
    return f'<span class="chip"><span class="pulse"></span>{e(p["status"])}</span>'

def pcard(p, h="h3", d=""):
    facts = "".join(f"<div>{e(k)}<b>{e(v)}</b></div>" for k, v in p["card"])
    return f'''<a class="pcard rv {d}" href="/projects/{p["slug"]}/" data-tags="{p["tags"]}">
  <div class="pcard-img">{img(p.get("card_img", p["cover"]), p["cover_alt"], "(max-width:660px) 100vw,(max-width:1020px) 50vw,33vw")}
    <div class="pcard-tags">{chip_status(p)}<span class="chip{" chip--gold" if p.get("role") == "partner" else ""}">{role_label(p)}</span></div>
    <div class="pcard-over"><{h}>{e(p["name"])}</{h}><p>{I["pin"]}{e(p["area_label"])}</p></div>
  </div>
  <div class="pcard-body">
    <div class="pfacts">{facts}</div>
    <div class="pcard-foot"><div class="price"><small>Starting price</small><b>{e(p["price"])}</b></div><span class="go">Details {I["arrow"]}</span></div>
  </div>
</a>'''

def filters_bar(target):
    n_all = len(PROJECTS)
    n_a = sum("apartment" in p["tags"] for p in PROJECTS); n_d = sum("duplex" in p["tags"] for p in PROJECTS)
    return f'''<div class="filters" data-filters="{target}" role="group" aria-label="Filter projects">
  <button class="filter on" data-f="all" aria-pressed="true">All<sup>{n_all}</sup></button>
  <button class="filter" data-f="apartment" aria-pressed="false">Apartments<sup>{n_a}</sup></button>
  <button class="filter" data-f="duplex" aria-pressed="false">Duplex &amp; villas<sup>{n_d}</sup></button>
</div>'''

def faq_list(items, cls=""):
    out = []
    for i, (q, a) in enumerate(items):
        out.append(f'<div class="faq"><button aria-expanded="false" aria-controls="fa{abs(hash(q))%99999}">{e(q)}<i aria-hidden="true"></i></button><div class="faq-a" id="fa{abs(hash(q))%99999}"><div><p>{e(a)}</p></div></div></div>')
    return f'<div class="faqs {cls}">' + "".join(out) + "</div>"

def enquiry_form(fid, title="Book a site visit", sub="Share your details and our team will call you back with prices, availability and visit timings.", project="", light=False, x=False):
    opts = "".join(f'<option{" selected" if n == project else ""}>{e(n)}</option>' for n in ["Not sure yet"] + [p["name"] for p in PROJECTS])
    xbtn = f'<button type="button" class="x" aria-label="Close">{I["close"]}</button>' if x else ""
    return f'''<form class="form{' form--light' if light else ''}" data-enquiry novalidate id="{fid}">{xbtn}
  <h3>{e(title)}</h3><p>{e(sub)}</p>
  <div class="fgrid">
    <div class="fld"><input id="{fid}-n" name="name" autocomplete="name" placeholder=" " required><label for="{fid}-n">Your name</label></div>
    <div class="fld"><input id="{fid}-p" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder=" " required><label for="{fid}-p">Phone number</label></div>
    <div class="fld fixed"><select id="{fid}-pr" name="project">{opts}</select><label for="{fid}-pr">Project</label><span class="caret">{I["down"]}</span></div>
    <div class="fld fixed"><select id="{fid}-d" name="visit" data-days><option value="">Any day that suits you</option></select><label for="{fid}-d">Preferred visit day</label><span class="caret">{I["down"]}</span></div>
    <div class="fld full"><textarea id="{fid}-m" name="message" placeholder=" "></textarea><label for="{fid}-m">Message (optional)</label></div>
  </div>
  <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
  <p class="ferr" role="alert" aria-live="polite"></p>
  <button class="btn btn--block" type="submit">Send enquiry <span>{I["arrow"]}</span></button>
  <p class="fnote">Prefer to talk? Call <a href="tel:{PHONE1_T}">{PHONE1}</a> or <a href="tel:{PHONE2_T}">{PHONE2}</a></p>
</form>'''

def contact_section(project=""):
    return f'''<section class="sec dark" id="contact" aria-labelledby="ct-h">
  <div class="wrap contact-grid">
    <div class="rv">
      <span class="label">Let's talk</span>
      <h2 id="ct-h">Book your <em>site visit</em> today.</h2>
      <p class="lead">Visit any of our projects with our team. We'll walk you through layouts, specifications and location, and answer every question honestly.</p>
      <ul class="clist">
        <li><a href="tel:{PHONE1_T}"><i>{I["phone"]}</i><div><small>Call us</small><b>{PHONE1}</b></div></a></li>
        <li><a href="tel:{PHONE2_T}"><i>{I["phone"]}</i><div><small>Also call</small><b>{PHONE2}</b></div></a></li>
        <li><a href="mailto:{EMAIL}"><i>{I["mail"]}</i><div><small>Email</small><b>{EMAIL}</b></div></a></li>
        <li><div><i>{I["pin"]}</i><div><small>Office</small><b>{e(ADDRESS)}</b></div></div></li>
      </ul>
    </div>
    <div class="rv d1">{enquiry_form("enq", project=project)}</div>
  </div>
</section>'''

def page_hero(crumb, label, title_html, lead, bg, bg_alt):
    return f'''<section class="phero">
  {img(bg, bg_alt, "100vw", eager=True)}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>{e(crumb)}</span></nav>
    <span class="label">{e(label)}</span>
    <h1>{title_html}</h1>
    <p class="lead">{e(lead)}</p>
  </div>
</section>'''

# ---------------------------------------------------------------- layout
def layout(path, title, desc, main, active=None, og="og-share.jpg", ld=None, hero=False):
    url = SITE + path
    full = title if ("Qasswa" in title or len(title) > 44) else f"{title} | Qasswa Buildtech"
    def navitem(t, h):
        cur = ' aria-current="page"' if active == t else ""
        if t == "Projects":
            mega = "".join(f'<a href="/projects/{p["slug"]}/"><img src="/assets/img/{p.get("card_img", p["cover"])}-640.webp" alt="" loading="lazy" width="640" height="400"><b>{e(p["name"])}</b><small>{e(p["status"])} · {e(p["area_label"])}</small></a>' for p in PROJECTS)
            return f'<li class="has-mega"><a href="{h}"{cur}>{t} {I["down"]}</a><div class="mega"><div class="mega-in">{mega}<div class="mega-foot"><span>{len(PROJECTS)} residential projects in Aligarh</span><a href="/projects/">View all projects →</a></div></div></div></li>'
        return f'<li><a href="{h}"{cur}>{t}</a></li>'
    nav = "".join(navitem(t, h) for t, h in NAV)
    dnav = "".join(f'<a href="{h}">{t}<small>0{i}</small></a>' for i, (t, h) in enumerate(NAV, 1))
    dproj = "".join(f'<a href="/projects/{p["slug"]}/"><img src="/assets/img/{p.get("card_img", p["cover"])}-640.webp" alt="" loading="lazy" width="64" height="48">{e(p["name"])}</a>' for p in PROJECTS)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    if path != "/":
        bits = [b for b in path.strip("/").split("/") if b]
        acc = ""
        for i, b in enumerate(bits):
            acc += "/" + b
            nm = title.split(" | ")[0].split(": ")[0] if i == len(bits) - 1 else {"projects": "Projects", "blog": "Blog"}.get(b, b.title())
            crumbs.append({"@type": "ListItem", "position": i + 2, "name": nm, "item": SITE + acc + "/"})
    extra = [WEBSITE] if path == "/" else [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}]
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in [ORG] + extra + (ld or []))
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Qasswa Buildtech">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/img/{og}"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c0b09">
<link rel="icon" href="/assets/img/icon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="preload" href="/assets/fonts/Manrope-2.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/CormorantGaramond-1.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<link rel="stylesheet" href="/assets/css/style.css?v={VER}">
<script>document.documentElement.classList.add("js")</script>
{lds}
</head>
<body class="{'has-hero' if hero else 'no-hero'}">
<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Qasswa Buildtech, home"><img src="/assets/img/logo-light.webp" width="480" height="330" alt="Qasswa Buildtech"></a>
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
    <div class="hdr-cta">
      <a class="hdr-phone" href="tel:{PHONE1_T}"><i>{I["phone"]}</i><div><small>Call us</small><b>{PHONE1}</b></div></a>
      <a class="btn" href="/contact/" data-enquire="">Enquire now</a>
      <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <nav aria-label="Mobile">{dnav}</nav>
  <div class="btns"><a class="btn btn--ghost-l" href="tel:{PHONE1_T}">{I["phone"]} Call</a><a class="btn" href="/contact/" data-enquire="">Enquire</a></div>
</div>
<main id="main">
{main}
</main>
<footer class="ftr">
  <div class="wrap">
    <div class="ftr-cta">
      <h2>Ready to find your <em>next home?</em></h2>
      <div class="btns"><a class="btn" href="/contact/" data-enquire="">Book a site visit</a><a class="btn btn--ghost-l" href="{WA}" target="_blank" rel="noopener">{I["wa"]} WhatsApp us</a></div>
    </div>
    <div class="ftr-main">
      <div>
        <img src="/assets/img/logo-light.webp" width="480" height="330" alt="Qasswa Buildtech" loading="lazy">
        <p>A residential real estate development and consultancy company in Aligarh, offering quality apartments, villas and plots with trusted developers.</p>
        <div class="soc">
          <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I["fb"]}</a>
          <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I["ig"]}</a>
          <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{I["wa"]}</a>
        </div>
      </div>
      <div><h4>Explore</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for t, h in NAV)}<li><a href="/property-in-aligarh/">Property in Aligarh</a></li></ul></div>
      <div><h4>Projects</h4><ul>{"".join(f'<li><a href="/projects/{p["slug"]}/">{e(p["name"])}</a></li>' for p in PROJECTS)}</ul></div>
      <div><h4>Get in touch</h4><ul>
        <li>{e(ADDRESS)}</li>
        <li><a href="tel:{PHONE1_T}">{PHONE1}</a> · <a href="tel:{PHONE2_T}">{PHONE2}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
    </div>
    <p class="ftr-word" aria-hidden="true">Qasswa</p>
    <div class="ftr-bot"><span>© <span id="year">2026</span> Qasswa Buildtech Pvt. Ltd. All rights reserved. · <a href="/privacy/">Privacy policy</a></span><span>Client Focused. Results Driven.</span></div>
  </div>
</footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{I["wa"]}</a>
<nav class="mbar" aria-label="Quick actions">
  <a href="tel:{PHONE1_T}">{I["phone"]}Call</a>
  <button type="button" data-enquire="">{I["mail"]}Enquire</button>
  <a class="wa" href="{WA}" target="_blank" rel="noopener">{I["wa"]}WhatsApp</a>
</nav>
<div class="modal" role="dialog" aria-modal="true" aria-label="Enquiry form" aria-hidden="true">{enquiry_form("modal-f", "Enquire now", x=True)}</div>
<div class="lb" role="dialog" aria-modal="true" aria-label="Image viewer" aria-hidden="true">
  <button type="button" class="x" aria-label="Close">{I["close"]}</button>
  <button type="button" class="lb-nav lb-prev" aria-label="Previous image">{I["arrow"]}</button>
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="">
  <button type="button" class="lb-nav lb-next" aria-label="Next image">{I["arrow"]}</button>
  <p class="lb-cap"></p>
</div>
<script src="/assets/js/main.js?v={VER}" defer></script>
</body>
</html>
'''

# ---------------------------------------------------------------- BLOG helpers
def fdate(d): return datetime.date.fromisoformat(d).strftime("%-d %b %Y")
def bcard(b, h="h3", d=""):
    return f'''<a class="bcard rv {d}" href="/blog/{b["slug"]}/" data-tags="{b["category"].lower().replace(" ", "-")}">
  <div class="bcard-img">{img("bc-" + b["slug"], b["title"], "(max-width:660px) 100vw,(max-width:1020px) 50vw,33vw")}<span class="chip">{e(b["category"])}</span></div>
  <div class="bcard-body"><div class="bmeta"><time datetime="{b["date"]}">{fdate(b["date"])}</time><span>{b["read"]} min read</span></div>
  <{h}>{e(b["title"])}</{h}><p>{e(b["excerpt"])}</p><span class="go">Read article {I["arrow"]}</span></div>
</a>'''

# ---------------------------------------------------------------- HOME
HERO_SLIDES = [P["al-bilal-heights"], P["cosmos-heights"], P["ashiyana-greens"], P["skyview"], P["aligarh-luxury-apartment"]]
def _defer(h): return h.replace(' srcset="', ' data-srcset="').replace(' src="', ' data-src="')
slides = "".join(f'<div class="slide">{img(p.get("hero_img", p["cover"]), p["cover_alt"], "100vw", eager=True) if i == 0 else _defer(img(p.get("hero_img", p["cover"]), p["cover_alt"], "100vw"))}</div>' for i, p in enumerate(HERO_SLIDES))
tabs = "".join(f'<button class="tab-h" type="button" role="tab" aria-selected="false"><small>0{i+1} · {e(p["status"])}</small><b>{e(p["name"])}</b><span>{e(p["area_label"])}</span></button>' for i, p in enumerate(HERO_SLIDES))
mq_items = ["4 BHK Residences", "Gated Communities", "Duplex Homes", "Site Visits on Request", "Aligarh", "Trusted Developers"]
mq = "".join(f"<span>{e(t)}</span>" for t in mq_items * 2)
proj_opts = "".join(f"<option>{e(p['name'])}</option>" for p in PROJECTS)

REVIEWS = [
 ("Munaf S.", "Exceptional experience working with Qasswa Buildtech! They guided us with complete honesty and always suggested what was best for us instead of just making a sale. Their positive attitude and caring nature made the entire experience smooth and memorable. Highly recommend for anyone looking to invest or buy property in Aligarh."),
 ("Mohammad U.", "Really impressed with the team at Qasswa Buildtech. They are knowledgeable about Aligarh properties and genuinely take the time to understand what the client is looking for. The team was responsive, professional, and honest with their suggestions. The complete experience was smooth and comfortable. Highly recommended!"),
 ("Abdul M.", "From Start to finish, the team at Qasswa Buildtech Pvt. Ltd. provided exceptional service. Their expertise and professionalism made buying my home a breeze…"),
 ("Nazim Q.", "Professional, Dedicated & trustworthy real estate consultant & developers in Aligarh. There deals are very transparent."),
]
def reviews_section(alt=False):
    star = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L10 14.9l-5.2 2.8 1-5.9L1.5 7.7l5.9-.8z"/></svg>'
    cards = "".join(f'<figure class="rev rv d{i}"><div class="stars" role="img" aria-label="5 out of 5 stars">{star * 5}</div><blockquote>“{e(t)}”</blockquote><figcaption><span class="av">{e(n[0])}</span><b>{e(n)}</b><small>Google review</small></figcaption></figure>' for i, (n, t) in enumerate(REVIEWS))
    return f'''<section class="sec{" alt" if alt else ""}" aria-labelledby="rev-h">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">Client reviews</span><h2 id="rev-h">What our clients <em>say.</em></h2></div><a class="arrow-link" href="{REVIEWS_URL}" target="_blank" rel="noopener">Read all reviews on Google <span>{I["arrow"]}</span></a></div>
    <div class="revs">{cards}</div>
  </div>
</section>'''

home = f'''<section class="hero" aria-label="Featured projects">
  <div class="slides">{slides}</div>
  <div class="hero-in"><div class="wrap">
    <h1><span class="kicker">Welcome to Qasswa Buildtech Pvt. Ltd.</span><span class="ln"><span>Aligarh's trusted</span></span><span class="ln"><span>real estate</span></span><span class="ln"><span><em>partner.</em></span></span></h1>
    <div class="hero-row">
      <div>
        <p class="lead">3 &amp; 4 BHK apartments, duplex homes and villas from ₹48 Lakh, across six ongoing projects, with honest guidance at every step. Interest-free instalments available.</p>
        <div class="btns"><a class="btn" href="/projects/">Explore projects {I["arrow"]}</a><a class="btn btn--ghost-l" href="/contact/" data-enquire="">Book a site visit</a></div>
      </div>
      <a class="scroll-cue" href="#main-next" aria-label="Scroll down"><span>Scroll</span><i></i></a>
    </div>
    <div class="tabs-h" role="tablist" aria-label="Featured projects">{tabs}</div>
  </div></div>
</section>

<section class="sec dark" id="main-next" aria-labelledby="sp-h">
  <div class="wrap">
    <div class="spot rv">
      <div class="spot-media">{img("al-bilal-elevation", "Al Bilal Heights building", "(max-width:900px) 100vw, 55vw", cls="img-rv")}<span class="chip chip--gold"><span class="pulse"></span>90% complete</span></div>
      <div class="spot-body">
        <span class="label">Featured project · Our partnership</span>
        <h2 id="sp-h">Al Bilal <em>Heights</em></h2>
        <p>Our flagship project, where Qasswa Buildtech is a partner and investor. An aesthetically designed gated community on the Baraula Bypass, now on the verge of completion: 2-side open 4 BHK apartments with uninterrupted views, only 6 apartments per floor, a grand entrance lobby, a high-speed lift and 3-tier security.</p>
        {progress_bar(P["al-bilal-heights"], "prog--dark")}
        <div class="kv">
          <div><small>Configuration</small><b>4 BHK</b></div>
          <div><small>Covered area</small><b>2,050 sq ft</b></div>
          <div><small>AMU campus</small><b>3 km</b></div>
          <div><small>JNMC hospital</small><b>3.5 km</b></div>
        </div>
        <div class="btns"><a class="btn" href="/projects/al-bilal-heights/">View details {I["arrow"]}</a><a class="btn btn--ghost-l" href="/contact/" data-enquire="Al Bilal Heights">Enquire</a></div>
      </div>
    </div>
  </div>
</section>

<section class="sec alt" aria-labelledby="pj-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="label">Signature projects</span><h2 id="pj-h">Find your <em>next address.</em></h2></div>
      <div>{arrow_link("/projects/", "View all projects")}</div>
    </div>
    <div class="pgrid pgrid--{len(PROJECTS)}" id="home-grid">{"".join(pcard(p, d=f"d{i}") if i < 2 else _defer(pcard(p, d=f"d{i}")) for i, p in enumerate(PROJECTS))}</div>
  </div>
</section>



{reviews_section()}
<section class="sec" aria-labelledby="who-h">
  <div class="wrap">
    <div class="intro">
      <div class="rv">
        <span class="label">Who we are</span>
        <h2 id="who-h" class="statement">A real estate partner that puts <em>your family's future</em> first, not the sale.</h2>
        <p>Qasswa Buildtech Pvt. Ltd. is a professionally managed real estate development and consultancy company based in Aligarh. We build homes through collaboration and development partnerships, and help buyers choose high-quality residential properties: apartments, villas and plots. We carry out extensive market research to find the most suitable homes for our clients.</p>
        <p>We work hand in hand with reputable builders and developers who have earned goodwill in the market, so every family we serve finds a home that truly fits.</p>
        <div class="btns" style="margin-top:30px">{arrow_link("/about/", "Our story")}</div>
      </div>
      <div class="media-stack rv d1">
        {img("about-meeting", "Qasswa Buildtech advisors discussing a property with clients", "(max-width:900px) 100vw, 45vw", cls="m1 img-rv")}
        {img("ashiyana-gate", "Entrance of Ashiyana Greens Phase-II", "(max-width:900px) 50vw, 22vw", cls="m2")}
        <div class="badge-round" aria-hidden="true">
          <svg viewBox="0 0 136 136"><defs><path id="circ" d="M68,68 m-52,0 a52,52 0 1,1 104,0 a52,52 0 1,1 -104,0"/></defs><text><textPath href="#circ">Client focused · Results driven · </textPath></text></svg>
          <b>Q</b>
        </div>
      </div>
    </div>
    <div class="stats">
      <div class="stat rv"><b><span data-count="{len(PROJECTS)}">{len(PROJECTS)}</span></b><span>Ongoing residential projects</span></div>
      <div class="stat rv d1"><b><span data-count="90">90</span><sup>%</sup></b><span>Built at Al Bilal Heights</span></div>
      <div class="stat rv d2"><b><sup class="pre">₹</sup><span data-count="48">48</span><sup>L</sup></b><span>Homes starting from</span></div>
      <div class="stat rv d3"><b><span data-count="33">33</span></b><span>Luxury villas planned at Aster Villas</span></div>
    </div>
  </div>
</section>

'''

faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQS]}
pages = {}
pages["/"] = ("Qasswa Buildtech Pvt. Ltd. | Flats, Villas & Property in Aligarh",
  "Qasswa Buildtech Pvt. Ltd., Aligarh: residential real estate development and consultancy. 3 & 4 BHK flats, duplexes and villas from ₹48 Lakh.",
  home, "Home", "og-share.jpg", None, True)

# ---------------------------------------------------------------- PROJECTS INDEX
pidx = page_hero("Projects", "Residential projects", "Our <em>signature</em> projects.",
  "3 & 4 BHK apartments, duplex homes and villas across Aligarh, from ₹48 Lakh. Open any project to see its gallery, floor plans, specifications and location.",
  "al-bilal-elevation", "Al Bilal Heights") + f'''
<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">{len(PROJECTS)} projects</span><h2>Explore by type.</h2></div>{filters_bar("all-grid")}</div>
    <div class="pgrid pgrid--{len(PROJECTS)}" id="all-grid">{"".join(pcard(p, "h2", f"d{i}") for i, p in enumerate(PROJECTS))}</div>
    <p class="pia-note" style="margin-top:28px">{arrow_link("/property-in-aligarh/", "Compare prices of all property in Aligarh")}</p>
  </div>
</section>'''
pages["/projects/"] = ("Flats, Villas & Duplex for Sale in Aligarh | Qasswa Buildtech", "Explore Qasswa Buildtech's 6 ongoing residential projects in Aligarh: 3 & 4 BHK apartments, duplex homes and villas, with photos and floor plans.", pidx, "Projects", "al-bilal-elevation.jpg", None, False)

# ---------------------------------------------------------------- PROJECT DETAIL
def detail(p):
    blocks, tabs_l = [], []
    def add(id_, title, sub, body):
        n = len(blocks) + 1
        tabs_l.append(f'<li><a href="#{id_}"><small>0{n}</small>{e(title)}</a></li>')
        blocks.append(f'<section class="blk" id="{id_}"><div class="blk-h"><span class="no">0{n}</span><div><h2>{e(title)}</h2><p>{e(sub)}</p></div></div><div class="blk-b">{body}</div></section>')
    ov = "".join(f"<p>{e(x)}</p>" for x in p["overview"])
    info = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["info"])
    snap_rows = "".join(f'<div><i>{I[ic]}</i><div><small>{e(k)}</small><b>{e(v)}</b></div></div>' for ic, k, v in p["snapshot"])
    add("overview", "Overview", f"About {p['name']}",
        progress_bar(p) + f'<div class="more-txt" id="ov-{p["slug"]}">{ov}</div><button class="more-btn" type="button" aria-expanded="false" aria-controls="ov-{p["slug"]}">Read more {I["down"]}</button>'
        f'<p class="sub">Property information</p><table class="info-t">{info}</table>')
    am = "".join(f'<p class="sub">{e(g)}</p><div class="amen">' + "".join(f'<div><i>{I[ic]}</i>{e(t)}</div>' for ic, t in items) + "</div>" for g, items in p["amenities"])
    add("amenities", "Amenities & highlights", "What makes this project special", am)
    if p["plans"]:
        figs = "".join(f'<figure><a href="/assets/img/{n}-1080.webp" data-lb="plan-{p["slug"]}" data-cap="{e(c)}">{img(n, c + " for " + p["name"], "(max-width:600px) 100vw, 360px")}</a><figcaption>{e(c)}<span>{e(s)}</span></figcaption></figure>' for n, c, s in p["plans"])
        add("floor-plans", "Floor plans", "Layouts and sizes", f'<p>{e(p["plan_note"])}</p><div class="plan{" plan--wide" if p.get("plans_wide") else ""}">{figs}</div>')
    if p["specs"]:
        groups = p["specs"] if isinstance(p["specs"][0][1], list) else [("", p["specs"])]
        sp = (f'<p>{e(p["specs_note"])}</p>' if p["specs_note"] else "") + "".join(
            (f'<details class="acc"{" open" if gi == 0 else ""}><summary>{e(g)}<i aria-hidden="true"></i></summary>' if g else "") + '<table class="info-t">' + "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in rows) + "</table>" + ("</details>" if g else "")
            for gi, (g, rows) in enumerate(groups))
        add("specifications", "Specifications", "Finishes and fittings", sp)
    if p.get("payment"):
        rows = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["payment"])
        notes = "".join(f"<li>{e(n)}</li>" for n in p.get("payment_notes", []))
        add("payment-plan", "Payment plan", "Interest-free instalments", f'<p><strong>No interest is charged on instalments.</strong> This project follows the schedule below from the brochure.</p><table class="info-t">{rows}</table><ul class="pay-notes">{notes}</ul>')
    else:
        add("payment-plan", "Payment plan", "Interest-free instalments", '<div class="ifree"><b>Interest-free instalments available</b><ol><li><span>1</span>Pay a down payment at booking.</li><li><span>2</span>Pay easy monthly instalments while the project is built.</li><li><span>3</span>Finish paying by completion. No interest, ever.</li></ol><p>Call or WhatsApp us for the exact amounts and schedule for your home.</p></div>')
    loc = f'<p>{e(p["location_text"])}</p>'
    if p["nearby"]:
        loc += '<div class="near">' + "".join(f'<div><span><i>{I[ic]}</i>{e(n)}</span><b>{e(d)}</b></div>' for ic, n, d in p["nearby"]) + "</div>"
    if p["map_img"]:
        loc += f'<p class="sub">Location map</p><a href="/assets/img/{p["map_img"][0]}-1080.webp" data-lb="map-{p["slug"]}" data-cap="{e(p["map_img"][1])}" style="display:block;border-radius:14px;overflow:hidden;border:1px solid var(--line);margin-bottom:20px">{img(p["map_img"][0], p["map_img"][1], "(max-width:1020px) 100vw, 760px")}</a>'
    if p["map_q"]:
        loc += f'<iframe class="map" title="Map of {e(p["map_q"])}" src="{gmap(p["map_q"])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'
    if p["nearby"] or p["map_img"] or p["map_q"]:
        add("location", "Location & commute", "The neighbourhood and nearby places", loc)
    if p["developer"]:
        dn, ab, dd = p["developer"]
        add("developer", "About the developer", "Who is building your home", f'<div class="dev"><div class="dev-logo">{e(ab)}</div><div><h3>{e(dn)}</h3><p>{e(dd)} {"Qasswa Buildtech is a partner and investor in this project, and your point of contact." if p.get("role") == "partner" else "Qasswa Buildtech is the promoter and your point of contact for this project."}</p></div></div>')
    add("faqs", "FAQs", "Common questions", faq_list(p["faqs"]))

    # gallery
    gl = p["gallery"]
    if len(gl) == 1:
        gal = f'<div class="gal" style="grid-template-columns:1fr;grid-template-rows:1fr"><a href="/assets/img/{gl[0][0]}-1080.webp" data-lb="g-{p["slug"]}" data-cap="{e(gl[0][1])}">{img(gl[0][0], p["name"] + " — " + gl[0][1], "100vw", eager=True)}</a></div>'
    elif len(gl) == 2:
        gal = '<div class="gal" style="grid-template-columns:1.5fr 1fr;grid-template-rows:1fr">' + "".join(f'<a href="/assets/img/{n}-1080.webp" data-lb="g-{p["slug"]}" data-cap="{e(c)}" style="grid-row:auto">{img(n, p["name"] + " — " + c, "(max-width:700px) 100vw, 60vw", eager=(i == 0))}</a>' for i, (n, c) in enumerate(gl)) + "</div>"
    elif len(gl) >= 5:
        gal = '<div class="gal gal--5">' + "".join(f'<a href="/assets/img/{n}-1080.webp" data-lb="g-{p["slug"]}" data-cap="{e(c)}">{img(n, p["name"] + " — " + c, "(max-width:700px) 100vw, 50vw" if i == 0 else "(max-width:700px) 50vw, 25vw", eager=(i == 0))}' + (f'<span class="more">{I["grid"]} View all {len(gl)}</span>' if i == 4 else "") + "</a>" for i, (n, c) in enumerate(gl)) + "</div>"
    else:
        gal = '<div class="gal">' + "".join(f'<a href="/assets/img/{n}-1080.webp" data-lb="g-{p["slug"]}" data-cap="{e(c)}">{img(n, p["name"] + " — " + c, "(max-width:700px) 100vw, 60vw" if i == 0 else "(max-width:700px) 50vw, 33vw", eager=(i == 0))}' + (f'<span class="more">{I["grid"]} View all {len(gl)}</span>' if i == len(gl) - 1 else "") + "</a>" for i, (n, c) in enumerate(gl)) + "</div>"

    br = ""
    if False:
        br = f'<a class="btn btn--ghost-l btn--block" href="{p["brochure"][0]}" target="_blank" rel="noopener">{I["download"]} Brochure (PDF, {p["brochure"][1]})</a>'
    _i = PROJECTS.index(p); related = [PROJECTS[(_i + k) % len(PROJECTS)] for k in range(1, 4)]
    dev_meta = f'<span>{I["hand"]}by {e(p["developer"][0])}</span>' if p["developer"] else ""
    main = f'''<section class="pd-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span><a href="/projects/">Projects</a></span><span>{e(p["name"])}</span></nav>
    <div class="pd-top">
      <div>
        <div class="chips">{chip_status(p)}<span class="chip {"chip--gold" if p.get("role") == "partner" else "chip--line"}">Qasswa: {role_label(p)}</span><span class="chip chip--line">{e(p["type"])}</span></div>
        <h1>{e(p["name"])}</h1>
        <div class="pd-meta"><span>{I["pin"]}{e(p["area_label"])}</span>{dev_meta}<span>{I["home"]}{e(p["tagline"])}</span></div>
      </div>
      <div class="pd-price"><small>Starting price</small><b>{e(p["price"])}</b><span>{e(p["price_note"])}</span></div>
    </div>
    {gal}
    <div class="pd-snap">{snap_rows}</div>
  </div>
</section>
<section class="pd-body">
  <div class="wrap pd-layout">
    <div>
      <nav class="tabsbar" aria-label="Sections"><ul>{"".join(tabs_l)}</ul></nav>
      {"".join(blocks)}
    </div>
    <aside class="side">
      <div class="price-card">
        <div class="top"><small>Starting price</small><b>{e(p["price"])}</b><p>{e(p["price_note"])}</p></div>
        <div class="acts">
          <a class="btn btn--block" href="tel:{PHONE1_T}">{I["phone"]} Call now</a>
          <a class="btn btn--wa btn--block" href="https://wa.me/917895541126?text={html.escape('Hello Qasswa Buildtech, I am interested in ' + p['name'] + '.').replace(' ', '%20')}" target="_blank" rel="noopener">{I["wa"]} WhatsApp</a>
          {br}
        </div>
      </div>
      {enquiry_form("side-" + p["slug"], "Quick enquiry", "Get prices, availability and site visit assistance.", project=p["name"])}
    </aside>
  </div>
</section>
<section class="sec alt" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">Explore more</span><h2 id="rel-h">Related <em>projects.</em></h2></div>{arrow_link("/projects/", "View all")}</div>
    <div class="pgrid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{"".join(pcard(x, d=f"d{i}") for i, x in enumerate(related))}</div>
  </div>
</section>'''
    ld = [{"@context": "https://schema.org", "@type": "Residence", "name": p["name"], "url": f"{SITE}/projects/{p['slug']}/",
           "image": f"{SITE}/assets/img/{p['cover']}-1080.webp", "description": " ".join(p["overview"])[:300],
           "address": {"@type": "PostalAddress", "streetAddress": p["area_label"].replace(", Aligarh", ""), "addressLocality": "Aligarh", "addressRegion": "Uttar Pradesh", "addressCountry": "IN"},
           "containedInPlace": {"@type": "City", "name": "Aligarh"}},
          {"@context": "https://schema.org", "@type": "Product", "name": p["name"] + ", Aligarh", "description": p["tagline"] + " in " + p["area_label"] + ".",
           "image": f"{SITE}/assets/img/{p['cover']}-1080.webp", "brand": {"@type": "Organization", "name": "Qasswa Buildtech"}, "category": p["type"],
           "offers": {"@type": "Offer", "priceCurrency": "INR", "price": price_num(p["price"]), "availability": "https://schema.org/InStock",
                      "url": f"{SITE}/projects/{p['slug']}/", "seller": {"@id": SITE + "/#org"}}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}]
    return main, ld

OG = {"aster-villas": "aster-render-1.jpg", "skyview": "sky-day.jpg", "aligarh-luxury-apartment": "ala-day.jpg", "al-bilal-heights": "al-bilal-elevation.jpg", "cosmos-heights": "cosmos-heights.jpg", "ashiyana-greens": "ashiyana-gate.jpg"}
STITLE = {
 "al-bilal-heights": "Al Bilal Heights: 4 BHK Apartments in Aligarh",
 "cosmos-heights": "Cosmos Heights: 4 BHK Apartments in Aligarh",
 "ashiyana-greens": "Ashiyana Greens Phase-II: Duplex Homes, Aligarh",
 "skyview": "SkyView: 3 & 4 BHK Apartments in Aligarh",
 "aligarh-luxury-apartment": "Aligarh Luxury Apartment: 3 & 4 BHK Flats",
 "aster-villas": "Aster Villas: 4-Bedroom Villas in Aligarh",
}
DESC = {
 "al-bilal-heights": "Al Bilal Heights, Baraula Bypass, Aligarh: 4 BHK apartments (2,050 sq ft), 6 per floor, gated with 3-tier security. About 90% complete.",
 "cosmos-heights": "Cosmos Heights, Aligarh: spacious 4 BHK apartments across 8 floors by Silver Stone Developers. View photos and book a site visit.",
 "ashiyana-greens": "Ashiyana Greens Phase-II, Chilkora, Aligarh: modern 4-bedroom duplex homes in a gated layout. View photos and book a site visit.",
 "skyview": "SkyView, Aligarh: ADA-approved 3 & 4 BHK apartments (1,381–2,354 sq ft) with 7 layouts. See floor plans, amenities and location.",
 "aligarh-luxury-apartment": "Aligarh Luxury Apartment, Manzoorgarhi Road: ADA-approved 3 & 4 BHK flats (1,506–1,845 sq ft). Floor plans and payment plan.",
 "aster-villas": "Aster Villas, Delhi Bypass Road, Aligarh: 33 double-storey 4-bedroom villas on about 200 sq yard plots. See plans and layout.",
}
for p in PROJECTS:
    m, ld = detail(p)
    pages[f"/projects/{p['slug']}/"] = (STITLE[p["slug"]], DESC[p["slug"]], m, "Projects", OG[p["slug"]], ld, False)

# ---------------------------------------------------------------- ABOUT
about = page_hero("About", "About us", "Built on trust, <em>one family at a time.</em>",
  "Client focused. Results driven. A professionally managed real estate company in Aligarh, helping families find quality homes.", "al-bilal-street", "Al Bilal Heights, Baraula Bypass") + f'''
<section class="sec">
  <div class="wrap split">
    <div class="rv">{img("cosmos-card", "Cosmos Heights, one of the projects Qasswa Buildtech promotes in Aligarh", "(max-width:900px) 100vw, 50vw", cls="img-rv")}</div>
    <div class="prose rv d1">
      <span class="label">Our story</span>
      <h2>Built on trust, <em>transparency</em> and care.</h2>
      <p>Qasswa Buildtech Pvt. Ltd. is a professionally managed real estate development and consultancy company based in Aligarh. We specialise in residential development through collaboration and development-partnership projects, and in helping buyers choose high-quality apartments, villas and plots. Our team carries out extensive market research to identify the most suitable properties for our clients.</p>
      <p>Our collaborative approach with reputable builders and developers, who have earned goodwill in the market, means we can meet the diverse needs of every client.</p>
      <p>We're dedicated to exceptional customer service. Our experts give reliable, trustworthy advice and guide you through every step of the process. We keep our dealings transparent and give you accurate information, because we know how important it is to find the right home.</p>
    </div>
  </div>
</section>
<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">What drives us</span><h2>Vision & <em>mission.</em></h2></div></div>
    <div class="vgrid vgrid--2">
      <div class="vcard rv"><div class="ic">{I["eye"]}</div><h3>Our vision</h3><p>To become the most reputable and well-known real estate company in Aligarh and the surrounding regions, earning the trust and confidence of our clients by providing excellent services and exceeding their expectations.</p></div>
      <div class="vcard rv d1"><div class="ic">{I["compass"]}</div><h3>Our mission</h3><p>To passionately discover quality living spaces that give our customers the best living experience, and to maximise their satisfaction by making sure every home we offer is of the highest quality.</p></div>
    </div>
  </div>
</section>
{reviews_section()}
@@IGABOUT@@'''
pages["/about/"] = ("About Us", "Qasswa Buildtech Pvt. Ltd. is a residential real estate development and consultancy company in Aligarh. Learn about our story, vision, mission and values.", about, "About", "og-share.jpg", None, False)

# ---------------------------------------------------------------- SERVICES
SVC_LONG = [
 ("Residential real estate development", "We specialise in developing residential projects through collaboration and development partnerships: we build homes such as duplexes and sell them, and we partner with landowners and developers on construction. We offer end-to-end solutions covering project conceptualisation, planning, construction and marketing, tailored to the needs of our investors and clients. At Al Bilal Heights, now about 90% complete, Qasswa Buildtech is a partner and investor."),
 ("Helping you choose the right home", "Tell us your budget, family size and preferred area. We shortlist from our six ongoing projects, from 3 BHK flats at ₹48 Lakh to 4-bedroom duplexes at ₹1.20 Cr, and explain the trade-offs honestly: size, floor, location, approval status and possession."),
 ("Site visits, arranged for you", "We book a time that suits you, meet you at the site and walk you through the building, the floor plans and the neighbourhood, so you can see the real thing before you decide."),
 ("Prices, brochures and paperwork", "We send current price lists, brochures and payment plans on WhatsApp, explain covered, super and carpet area, and help you check approvals and documents before you pay a booking amount."),
 ("Marketing for developers", "As promoter for SkyView, Aligarh Luxury Apartment, Cosmos Heights, Ashiyana Greens and Aster Villas, we market projects to serious buyers and manage enquiries and site visits from first call to booking."),
 ("Investment advisory", "We advise clients who want to buy property as an investment: which project, which unit and what to expect, based on our own experience investing alongside developers we trust."),
]
services = page_hero("Services", "Our services", "Everything you need to buy, sell or <em>invest.</em>",
  "Residential development and real estate consultancy: we build homes through development partnerships, and guide buyers from the first call to the day they get the keys.", "sky-day", "SkyView, Aligarh") + f'''
<section class="sec">
  <div class="wrap">
    {"".join(f'<div class="svc-row rv"><span class="n">0{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(SVC_LONG))}
  </div>
</section>
<section class="sec dark">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">How it works</span><h2>A simple, <em>transparent</em> process.</h2></div></div>
    <div class="scards">{"".join(f'<div class="scard rv d{i}"><span class="n">0{i+1}</span><div class="ic">{I[ic]}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (ic, (t, d)) in enumerate(zip(["phone", "grid", "key", "hand"], STEPS)))}</div>
  </div>
</section>
'''
pages["/services/"] = ("Residential Development & Real Estate Consultancy in Aligarh", "Qasswa Buildtech: residential development through collaboration and development partnerships, plus real estate consultancy, sales and investment advice in Aligarh.", services, "Services", "og-share.jpg", None, False)

# ---------------------------------------------------------------- CONTACT
contact = page_hero("Contact", "Contact us", "Let's find your home <em>together.</em>",
  "Call, WhatsApp or visit our office in Aligarh. We'll help you shortlist projects and arrange site visits at a time that suits you.", "cosmos-card", "Cosmos Heights") + contact_section() + f'''
<section class="sec--sm" style="background:var(--night)">
  <div class="wrap">
    <iframe class="map" style="height:440px;filter:grayscale(.2)" title="Map: Qasswa Buildtech office at Paragon Plaza, Anoopshahr Road, Aligarh" src="{OFFICE_MAP}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>
<section class="sec">
  <div class="wrap faq-grid">
    <div><span class="label">FAQs</span><h2>Before you <em>visit.</em></h2></div>
    <div>{faq_list(HOME_FAQS)}</div>
  </div>
</section>'''
pages["/contact/"] = ("Contact Us", f"Contact Qasswa Buildtech in Aligarh. Call {PHONE1} or {PHONE2}, WhatsApp us, or visit our office at Paragon Plaza, Anoopshahr Road, near FM Tower, Aligarh.", contact, "Contact", "og-share.jpg", [faq_ld], False)

# ---------------------------------------------------------------- PRIVACY
privacy = page_hero("Privacy policy", "Legal", "Privacy <em>policy.</em>",
  "How Qasswa Buildtech uses the details you share with us.", "about-meeting", "Office") + f'''
<section class="sec">
  <div class="wrap" style="max-width:820px">
    <div class="prose">
      <p><b>Last updated: December 2026</b></p>
      <h2>What we collect</h2>
      <p>When you send an enquiry, the details you typed (your name, phone number, the project you are interested in, a preferred visit day and your message) are emailed to our team at {EMAIL}. The email is delivered by FormSubmit (formsubmit.co), a form-to-email service. If you message us on WhatsApp, WhatsApp's own privacy policy applies. If you call or email us, we receive your phone number or email address.</p>
      <h2>How we use it</h2>
      <p>We use your details only to reply to your enquiry: to share prices, brochures and availability, and to arrange site visits. We may share your enquiry with the developer of the project you asked about, so they can help with your booking. We do not sell your details.</p>
      <h2>How long we keep it</h2>
      <p>We keep enquiry details for as long as we are in touch about a property, and delete them when you ask us to.</p>
      <h2>Cookies and tracking</h2>
      <p>This website does not use advertising cookies. Maps on project and contact pages are provided by Google Maps and follow Google's own privacy policy.</p>
      <h2>Your choices</h2>
      <p>To see, correct or delete the details we hold about you, contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE1_T}">{PHONE1}</a>.</p>
      <h2>Contact</h2>
      <p>Qasswa Buildtech Pvt. Ltd., {e(ADDRESS)}.</p>
    </div>
  </div>
</section>'''
pages["/privacy/"] = ("Privacy Policy", "How Qasswa Buildtech collects and uses the details you share through enquiries, calls and WhatsApp.", privacy, None, "og-share.jpg", None, False)


IG_TILES = [("ig-al-bilal-book","Al Bilal Heights"),("ig-cosmos","Cosmos Heights"),("ig-aster-villas","Aster Villas launch"),("ig-types","Types of real estate"),
            ("ig-amenities","Top six amenities"),("ig-ashiyana","Ashiyana Greens"),("ig-dos","Investing do's and don'ts"),("ig-realtors","Benefits of an advisor")]
IG_EDU = [("ig-types","Types of real estate"),("ig-amenities","Top six amenities"),("ig-dos","Investing do's and don'ts"),("ig-realtors","Benefits of an advisor"),
          ("ig-steps","Home-buying steps"),("ig-investing","Investing in real estate"),("ig-sell","Selling faster"),("ig-apartments","Apartments explained")]
def ig_section(alt=False, items=None):
    tiles = "".join(f'<a class="ig-tile rv d{i%4}" href="{IG}" target="_blank" rel="noopener" aria-label="{e(t)} on Instagram">{img(n, t, "(max-width:700px) 50vw, 25vw")}<span>{I["ig"]}</span></a>' for i, (n, t) in enumerate(items or IG_TILES))
    return f'''
<section class="sec{" alt" if alt else ""}" aria-labelledby="ig-h">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">On Instagram</span><h2 id="ig-h">Follow <em>@qasswabuildtech.</em></h2></div><a class="btn btn--ghost" href="{IG}" target="_blank" rel="noopener">{I["ig"]} Follow on Instagram</a></div>
    <div class="igrid">{tiles}</div>
  </div>
</section>'''
_h = pages["/about/"]; pages["/about/"] = (_h[0], _h[1], _h[2].replace("@@IGABOUT@@", ig_section(alt=True))) + tuple(_h[3:])

# ---------------------------------------------------------------- BLOG pages
cats = []
for b in POSTS:
    if b["category"] not in cats: cats.append(b["category"])
bfilters = '<div class="filters" data-filters="blog-grid" data-card=".bcard" role="group" aria-label="Filter articles"><button class="filter on" data-f="all" aria-pressed="true">All<sup>' + str(len(POSTS)) + '</sup></button>' + "".join(
    f'<button class="filter" data-f="{c.lower().replace(" ", "-")}" aria-pressed="false">{e(c)}<sup>{sum(b["category"] == c for b in POSTS)}</sup></button>' for c in cats) + "</div>"
feat = POSTS[0]
blog_idx = page_hero("Blog", "Insights & guides", "The Qasswa <em>journal.</em>",
  "Honest guides to buying, investing in and selling property in Aligarh: buyer checklists, payment plans, approvals and investment basics.", "blog-hero", "") + f'''
<section class="sec">
  <div class="wrap">
    <a class="bfeat rv" href="/blog/{feat["slug"]}/">
      <div class="bfeat-img">{img("bc-" + feat["slug"], feat["title"], "(max-width:900px) 100vw, 55vw")}</div>
      <div class="bfeat-body"><span class="label">Featured · {e(feat["category"])}</span><h2>{e(feat["title"])}</h2><p>{e(feat["excerpt"])}</p>
      <div class="bmeta"><time datetime="{feat["date"]}">{fdate(feat["date"])}</time><span>{feat["read"]} min read</span></div><span class="btn">Read article {I["arrow"]}</span></div>
    </a>
  </div>
</section>
<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">{len(POSTS)} articles</span><h2>All <em>articles.</em></h2></div>{bfilters}</div>
    <div class="bgrid" id="blog-grid">{"".join(bcard(b, "h2", f"d{i%3}") for i, b in enumerate(POSTS))}</div>
  </div>
</section>
'''
pages["/blog/"] = ("Blog: Home-Buying Guides for Aligarh", "Guides from Qasswa Buildtech on buying, investing in and selling property in Aligarh: ADA approval, payment plans, area terms, site visit checklists and more.", blog_idx, "Blog", "blog-hero.jpg", None, False)

def render_block(bl):
    k = bl[0]
    if k == "p": return f"<p>{bl[1]}</p>"
    if k == "h2":
        return f'<h2 id="{bl[1].lower().replace(" ", "-").replace("…", "").replace(",", "").replace("?", "")}">{bl[1]}</h2>'
    if k in ("ul", "ol"): return f"<{k}>" + "".join(f"<li>{x}</li>" for x in bl[1]) + f"</{k}>"
    if k == "note": return f'<aside class="art-note"><i>{I["compass"]}</i><p>{bl[1]}</p></aside>'
    if k == "table":
        hd = "".join(f"<th>{x}</th>" for x in bl[1]); rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in bl[2])
        return f'<div class="art-table"><table><thead><tr>{hd}</tr></thead><tbody>{rows}</tbody></table></div>'
    if k == "img":
        return f'<figure class="art-img">{img(bl[1], bl[2], "(max-width:1020px) 100vw, 720px")}<figcaption>{e(bl[2])}</figcaption></figure>'
    if k == "project":
        pr = P[bl[1]]
        return f'<a class="art-proj" href="/projects/{pr["slug"]}/">{img(pr.get("card_img", pr["cover"]), pr["name"], "200px")}<div><small>{e(pr["status"])} · {e(pr["area_label"])}</small><b>{e(pr["name"])}</b><span>{e(pr["tagline"])}</span></div><i>{I["arrow"]}</i></a>'
    raise ValueError(k)

for i, b in enumerate(POSTS):
    toc = "".join(f'<li><a href="#{x[1].lower().replace(" ", "-").replace("…", "").replace(",", "").replace("?", "")}">{x[1]}</a></li>' for x in b["body"] if x[0] == "h2")
    more = [x for x in POSTS if x["slug"] != b["slug"]][:3]
    body = "".join(render_block(x) for x in b["body"])
    share_url = f"{SITE}/blog/{b['slug']}/"
    wa_share = "https://wa.me/?text=" + (b["title"] + " " + share_url).replace(" ", "%20").replace("&", "%26")
    main = f'''<article>
<header class="art-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span><a href="/blog/">Blog</a></span><span>{e(b["category"])}</span></nav>
    <span class="label">{e(b["category"])}</span>
    <h1>{e(b["title"])}</h1>
    <p class="lead">{e(b["excerpt"])}</p>
    <div class="bmeta"><span>By the Qasswa Buildtech team</span><time datetime="{b["date"]}">{fdate(b["date"])}</time><span>{b["read"]} min read</span></div>
    {f'<a class="ig-src" href="{IG}" target="_blank" rel="noopener">{I["ig"]} From our Instagram series, {b["ig"]}</a>' if b.get("ig") else ""}
    <div class="art-cover{" art-cover--sq" if b.get("ig") else ""}">{img(b["cover"] if b.get("ig") else "bc-" + b["slug"], b["cover_alt"] if b.get("ig") else b["title"], "(max-width:1100px) 100vw, 1100px", eager=True)}</div>
  </div>
</header>
<div class="sec art-wrap">
  <div class="wrap art-grid">
    <div class="art-body">{body}</div>
    <aside class="art-side">
      <div class="art-toc"><small>In this article</small><ol>{toc}</ol></div>
      <div class="art-share"><small>Share</small><a href="{wa_share}" target="_blank" rel="noopener">{I["wa"]} WhatsApp</a><a href="https://www.facebook.com/sharer/sharer.php?u={share_url}" target="_blank" rel="noopener">{I["fb"]} Facebook</a></div>
      <div class="art-cta"><b>Planning a site visit?</b><p>We'll arrange visits and help you compare projects honestly.</p><a class="btn btn--block" href="/contact/" data-enquire="">Enquire now</a></div>
    </aside>
  </div>
</div>
</article>
<section class="sec alt" aria-labelledby="more-h">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">Keep reading</span><h2 id="more-h">More <em>articles.</em></h2></div>{arrow_link("/blog/", "All articles")}</div>
    <div class="bgrid">{"".join(bcard(x, d=f"d{j}") for j, x in enumerate(more))}</div>
  </div>
</section>'''
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": b["title"], "description": b["excerpt"],
           "datePublished": b["date"], "image": f"{SITE}/assets/img/bc-{b['slug']}.jpg", "url": share_url,
           "author": {"@type": "Organization", "name": "Qasswa Buildtech"}, "publisher": {"@id": SITE + "/#org"}}]
    pages[f"/blog/{b['slug']}/"] = (b["title"], b["excerpt"], main, "Blog", "bc-" + b["slug"] + ".jpg", ld, False)

# ---------------------------------------------------------------- PROPERTY IN ALIGARH (search landing page)
def _cfg(x): return {"aster-villas": "4 Bed villas"}.get(x["slug"], dict(x["card"]).get("Config", ""))
def _size(x):
    c = dict(x["card"])
    return c["Area"] if "Area" in c else (c["Plot"] + " plot" if "Plot" in c else "On request")
_flats3 = [x for x in PROJECTS if "apartment" in x["tags"] and "3" in _cfg(x)]
_flats4 = [x for x in PROJECTS if "apartment" in x["tags"] and "4" in _cfg(x)]
_villas = [x for x in PROJECTS if "duplex" in x["tags"]]
_rows = "".join(f'<tr><th><a href="/projects/{x["slug"]}/">{e(x["name"])}</a></th><td>{e(x["type"])}</td><td>{e(_cfg(x))}</td><td>{e(_size(x))}</td><td>{e(x["area_label"].replace(", Aligarh", ""))}</td><td><b>{e(x["price"])}</b></td></tr>' for x in sorted(PROJECTS, key=lambda y: price_num(y["price"])))
PIA_FAQS = [
 ("What is the price of a flat in Aligarh?", "At Qasswa Buildtech's projects, 3 & 4 BHK flats start from ₹48 Lakh at SkyView, ₹50 Lakh at Aligarh Luxury Apartment, ₹65 Lakh at Al Bilal Heights and ₹70 Lakh at Cosmos Heights. Duplex homes and villas start from ₹1 Cr. Call us for the full price list."),
 ("Which areas of Aligarh do your projects cover?", "Our projects are on the Baraula Bypass, Manzoorgarhi Road, Delhi Bypass Road (Manjoor Garhi), Chilkora near Rainbow III, near Monarch Apartment, and in central Aligarh."),
 ("Do you offer instalments on property in Aligarh?", "Yes. Interest-free instalments are available: pay a down payment at booking, then instalments until the project is complete. No interest is charged."),
 ("Are your projects ADA approved?", "Aligarh Luxury Apartment and SkyView are ADA approved, as stated in their brochures. Ask us about the approvals for any other project before you book."),
 ("How do I book a site visit?", f"Call {PHONE1} or {PHONE2}, message us on WhatsApp, or send an enquiry from our website. Our office is at {ADDRESS}."),
]
def _grid(lst): return '<div class="pgrid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">' + "".join(pcard(x, "h3", f"d{i}") for i, x in enumerate(lst)) + "</div>"
pia = page_hero("Property in Aligarh", "Property for sale in Aligarh", "Property for sale <em>in Aligarh.</em>",
  f"New 3 & 4 BHK flats, duplex homes and villas across Aligarh from ₹48 Lakh, with interest-free instalments. {len(PROJECTS)} ongoing projects, one trusted team: Qasswa Buildtech Pvt. Ltd.",
  "sky-day", "SkyView, Aligarh") + f"""
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><div><span class="label">Prices at a glance</span><h2>New projects in Aligarh, <em>compared.</em></h2></div></div>
    <div class="tbl-wrap"><table class="info-t pia-t"><thead><tr><th>Project</th><th>Type</th><th>Configuration</th><th>Size</th><th>Location</th><th>Starting price</th></tr></thead><tbody>{_rows}</tbody></table></div>
    <p class="pia-note">Starting prices. Interest-free instalments available on every project. Call for the full price list and availability.</p>
  </div>
</section>
<section class="sec alt"><div class="wrap">
  <div class="sec-head"><div><span class="label">Apartments</span><h2>3 BHK flats <em>in Aligarh.</em></h2></div></div>{_grid(_flats3)}
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="label">Apartments</span><h2>4 BHK flats <em>in Aligarh.</em></h2></div></div>{_grid(_flats4)}
</div></section>
<section class="sec alt"><div class="wrap">
  <div class="sec-head"><div><span class="label">Duplex &amp; villas</span><h2>Duplex homes and villas <em>in Aligarh.</em></h2></div></div>{_grid(_villas)}
</div></section>
<section class="sec"><div class="wrap narrow">
  <div class="sec-head"><div><span class="label">Questions</span><h2>Buying property <em>in Aligarh.</em></h2></div></div>
  {faq_list(PIA_FAQS)}
</div></section>"""
_pia_ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": "Property for sale in Aligarh by Qasswa Buildtech",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/projects/{x['slug']}/", "name": x["name"]} for i, x in enumerate(PROJECTS)]},
           {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in PIA_FAQS]}]
pages["/property-in-aligarh/"] = ("Property for Sale in Aligarh: Flats, Villas & Duplex from ₹48 Lakh",
  "New flats, duplex homes and villas for sale in Aligarh from ₹48 Lakh: compare prices, sizes and locations of 6 projects. Interest-free instalments.",
  pia, "Projects", "og-share.jpg", _pia_ld, False)

# ---------------------------------------------------------------- write
for path, (title, desc, body, active, og, ld, hero) in pages.items():
    out = ROOT + path + "index.html"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(layout(path, title, desc, body, active, og, ld, hero))
    print("wrote", out)

nf = f'''<section class="nf"><div class="wrap"><p class="big">404</p><h1>This page has moved.</h1><p class="lead" style="margin:0 auto 32px">The page you were looking for doesn't exist. Explore our projects instead.</p><div class="btns" style="justify-content:center"><a class="btn" href="/projects/">View projects</a><a class="btn btn--ghost-l" href="/">Back to home</a></div></div></section>'''
open(ROOT + "/404.html", "w").write(layout("/404.html", "Page not found", "This page has moved or no longer exists. Explore Qasswa Buildtech's residential projects in Aligarh instead.", nf).replace(f'<link rel="canonical" href="{SITE}/404.html">', '<meta name="robots" content="noindex">'))
open(ROOT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(ROOT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n" for p in pages) + "</urlset>\n")
open(ROOT + "/_redirects", "w").write("""/about-me/          /about/        301
/about-me           /about/        301
/blog/skyview-vs-aligarh-luxury-apartment/  /blog/  301
/blog/aster-villas-luxury-villas-aligarh/  /projects/aster-villas/  301
/blog/aligarh-neighbourhood-guide/  /blog/  301
/our-projects/      /projects/     301
/our-projects       /projects/     301
/index.php/about-me/  /about/      301
/index.php/services/  /services/   301
/index.php/contact/   /contact/    301
/shop/*             /              301
/events/*           /              301
/wp-content/uploads/2026/10/Qasswa_Buildtech_Brochure.pdf  /assets/docs/Qasswa_Buildtech_Brochure.pdf  301
/wp-content/uploads/2026/10/Aashiana-Greens-Duplex-Brochure.pdf  /assets/docs/Aashiana-Greens-Duplex-Brochure.pdf  301
/sitemap-*          /404.html      410
/sitemap_index.xml  /404.html      410
/wp-admin/*         /404.html      410
/wp-includes/*      /404.html      410
/wp-content/*       /404.html      410
/wp-json/*          /404.html      410
/wp-login.php       /404.html      410
/xmlrpc.php         /404.html      410
""")
# ---------------------------------------------------------------- .htaccess (for Apache / Hostinger hosting)
def _htaccess():
    rules = []
    for line in open(ROOT + "/_redirects").read().splitlines():
        parts = line.split()
        if len(parts) < 2: continue
        src, dst = parts[0], parts[1]
        if len(parts) > 2 and parts[2] == "410": continue
        pat = src.lstrip("/")
        if pat.endswith("/*"):
            rx = "^" + re.escape(pat[:-2]) + "(/.*)?$"
        else:
            rx = "^" + re.escape(pat.rstrip("/")) + "/?$"
        rules.append(f"RewriteRule {rx} {dst} [R=301,L,NC]")
    return """# Qasswa Buildtech static site
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# Always use https://qasswabuildtech.com (no www)
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^(.*)$ https://qasswabuildtech.com/$1 [R=301,L]

# Old WordPress pages and files moved to the new site
""" + "\n".join(rules) + """

# Spam sitemaps added by the old hack, and old WordPress addresses: gone for good
RewriteRule ^sitemap-[0-9]+\\.xml$ - [G,L,NC]
RewriteRule ^(wp-admin|wp-includes|wp-content|wp-json)(/.*)?$ - [G,L,NC]
RewriteRule ^(wp-login\\.php|xmlrpc\\.php|wp-config\\.php|sitemap_index\\.xml)$ - [G,L,NC]
</IfModule>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "SAMEORIGIN"
<FilesMatch "\\.(webp|jpg|jpeg|png|svg|woff2|pdf)$">
Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
<FilesMatch "\\.(css|js)$">
Header set Cache-Control "public, max-age=604800"
</FilesMatch>
<FilesMatch "\\.html$">
Header set Cache-Control "no-cache"
</FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml text/plain
</IfModule>
"""
open(ROOT + "/.htaccess", "w").write(_htaccess())

print("done")
