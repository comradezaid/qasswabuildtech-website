"""Blog articles for the Qasswa Buildtech site.

Each post is a dict. "body" is a list of blocks:
  ("p", text)            paragraph (may contain simple <a>/<strong> HTML)
  ("h2", text)           section heading
  ("ul", [items])        bullet list
  ("ol", [items])        numbered list
  ("table", [header], [[row], ...])
  ("note", text)         highlighted tip box
  ("project", slug)      card linking to a project page
Newest post first.
"""

POSTS = [
 {
  "slug": "covered-area-vs-super-area",
  "title": "Covered area, super area, carpet area: what you're really paying for",
  "excerpt": "Brochures quote different kinds of area. Learn what each one means so you can compare flats fairly before you book.",
  "category": "Buyer guides", "date": "2026-12-12", "read": 4,
  "cover": "al-bilal-floor-plan", "cover_alt": "A 4 BHK apartment floor plan",
  "body": [
   ("p", "Two flats can both be called \"2,000 sq ft\" and still feel very different inside. That's because builders measure area in different ways. Understanding the three common terms helps you compare projects fairly and ask the right questions."),
   ("h2", "The three terms"),
   ("ul", [
     "<strong>Carpet area</strong>: the usable floor area inside your flat, measured wall to wall. It's the space you can actually lay a carpet on.",
     "<strong>Covered (built-up) area</strong>: carpet area plus the thickness of the walls, and usually balconies inside the flat's footprint.",
     "<strong>Super (saleable) area</strong>: built-up area plus your proportionate share of common spaces like the lobby, staircase, lift shaft and corridors.",
   ]),
   ("note", "Under RERA rules, builders must state the carpet area of each flat. If a brochure shows only super or covered area, ask for the carpet area in writing."),
   ("h2", "A worked example"),
   ("p", "Say a 4 BHK flat has a covered area of 2,040 sq ft and a super area of 2,240 sq ft. The difference of 200 sq ft (about 9%) is the flat's share of the building's common areas, such as the lobby, stairs and lift shaft. Two flats with the same super area can therefore have quite different covered and carpet areas."),
   ("h2", "How to compare two projects"),
   ("ol", [
     "Make sure you're comparing the <strong>same type of area</strong>: covered with covered, super with super.",
     "Ask each builder for the <strong>carpet area</strong> and work out the price per sq ft of carpet area too.",
     "Look at the <strong>room sizes</strong> on the floor plan. A good layout with less wasted corridor space can feel bigger than a larger flat.",
     "Check what's <strong>included in common areas</strong>. Lifts, a lobby and parking all add to the super area, but they also add convenience.",
   ]),
   ("p", "If you'd like help reading a floor plan, send it to us on WhatsApp and we'll walk you through it."),
  ],
 },
 {
  "slug": "why-ada-approval-matters",
  "title": "Why ADA approval matters when you buy a flat in Aligarh",
  "excerpt": "An approved building plan protects your investment. Here's what ADA approval means and the documents to ask for before you book.",
  "category": "Buyer guides", "date": "2026-12-05", "read": 4,
  "cover": "cover-ada", "cover_alt": "Why ADA approval matters",
  "body": [
   ("p", "In Aligarh, building plans are sanctioned by the <strong>Aligarh Development Authority (ADA)</strong>. When a project is \"ADA approved\", the authority has approved its map: the land use, the number of floors, setbacks, parking and other rules. For a buyer, that approval is one of the most important checks you can make."),
   ("h2", "Why it matters to you"),
   ("ul", [
     "<strong>Peace of mind</strong>: an approved building is far less likely to face sealing or demolition notices later.",
     "<strong>Easier home loans</strong>: banks generally want to see an approved map before they finance a flat.",
     "<strong>Better resale value</strong>: future buyers and their banks will ask the same questions you do.",
   ]),
   ("h2", "Documents to ask for"),
   ("ol", [
     "The <strong>sanctioned building map</strong> from ADA, and check that the floors being built match it.",
     "The project's <strong>UP RERA registration number</strong>, where applicable, which you can verify on the UP RERA website.",
     "<strong>Land title documents</strong> showing the developer's right to build on the land.",
     "A copy of the <strong>agreement for sale</strong>, with the payment plan, possession date and cancellation terms in writing.",
   ]),
   ("note", "Approval is a minimum, not a guarantee of quality. Always visit the site and look at the construction too."),
   ("h2", "How we can help"),
   ("p", "Ask us before you book and we'll help you check the approval documents for any flat you're considering, and explain what to look for in them."),
  ],
 },
 {
  "slug": "construction-linked-payment-plans",
  "title": "Construction-linked payment plans, explained simply",
  "excerpt": "Booking amount, instalments, GST and cancellation terms: how a typical payment plan works, with an example schedule.",
  "category": "Buyer guides", "date": "2026-11-28", "read": 4,
  "cover": "cover-payment", "cover_alt": "Payment plans, explained simply",
  "body": [
   ("p", "When you buy a flat that's still being built, you usually don't pay everything at once. Instead, you pay in stages over the construction period. Here's how that works, with a typical schedule as an example."),
   ("h2", "A typical payment schedule"),
   ("table", ["Stage", "Share of price"], [
     ["At booking", "30%"], ["After 2 months", "10%"], ["After 4 months", "10%"], ["After 6 months", "15%"],
     ["After 8 months", "10%"], ["After 10 months", "10%"], ["After 12 months", "10%"], ["At possession", "5%"],
   ]),
   ("p", "Builders often add terms such as a <strong>5% discount on full cash payment</strong>, <strong>GST at 5% extra</strong>, and a <strong>5% charge on late payments</strong>. Possession is given only after full payment."),
   ("h2", "Five things to check in any payment plan"),
   ("ol", [
     "<strong>Is GST included?</strong> Usually it isn't. Add it to your budget from the start.",
     "<strong>What are the late-payment charges?</strong> Plan your finances so instalments are never missed.",
     "<strong>What happens if you cancel?</strong> Many builders deduct a share of the amount paid (often around 10%) and refund the balance later. Get the exact terms in writing.",
     "<strong>Are there other charges?</strong> Ask about parking, maintenance deposits, registry and stamp duty.",
     "<strong>Can your bank fund the instalments?</strong> If you're taking a home loan, check that your bank will disburse on this schedule.",
   ]),
   ("note", "Every project page on our site has an EMI calculator, so you can estimate your monthly loan payments in seconds."),
  ],
 },
 {
  "slug": "site-visit-checklist",
  "title": "Your site visit checklist: 12 things to check before you book",
  "excerpt": "A printable checklist for your next site visit, from the approach road to water supply, lifts, parking and paperwork.",
  "category": "Buyer guides", "date": "2026-11-20", "read": 5,
  "cover": "cover-sitevisit", "cover_alt": "Your site visit checklist",
  "body": [
   ("p", "Photos and 3D renders are a good start, but nothing replaces walking around the site yourself. Take this checklist with you on your next visit."),
   ("h2", "Location"),
   ("ol", [
     "<strong>The approach road</strong>: is it wide, paved and lit at night? Visit once in the evening too.",
     "<strong>Daily needs</strong>: how far are schools, hospitals, markets and your workplace? Time the drive.",
     "<strong>Drainage</strong>: ask neighbours whether the area floods in the monsoon.",
   ]),
   ("h2", "The building"),
   ("ol", [
     "<strong>Structure</strong>: ask whether it's an earthquake-resistant RCC frame, and look at the quality of the work already done.",
     "<strong>Lifts and backup</strong>: how many lifts, of what capacity, and do they run on power backup?",
     "<strong>Water</strong>: where does it come from (municipal supply, bore well) and is there storage?",
     "<strong>Parking</strong>: is it covered or in a basement, and is a space allotted to each flat?",
     "<strong>Security</strong>: is there a gate, guards, CCTV and fire-fighting equipment?",
   ]),
   ("h2", "Your flat"),
   ("ol", [
     "<strong>Light and air</strong>: which direction does it face, and does every room have a window?",
     "<strong>Room sizes</strong>: bring a tape measure and check them against the floor plan.",
   ]),
   ("h2", "Paperwork"),
   ("ol", [
     "<strong>Approvals</strong>: ask to see the sanctioned map (ADA approval) and the RERA registration where applicable.",
     "<strong>Costs in writing</strong>: get the full price, payment plan, GST and every extra charge on paper before you pay anything.",
   ]),
   ("note", "Book a visit with us and we'll come along, answer questions honestly, and help you compare projects."),
  ],
 },
 {
  "slug": "aligarh-neighbourhood-guide",
  "title": "Where to buy in Aligarh: a guide to the areas around our projects",
  "excerpt": "Baraula Bypass, Manzoorgarhi Road, Delhi Bypass Road and Chilkora: what each area offers and which projects you'll find there.",
  "category": "Neighbourhoods", "date": "2026-11-12", "read": 5,
  "cover": "al-bilal-location-map", "cover_alt": "Location key plan of the Baraula Bypass area, Aligarh",
  "body": [
   ("p", "Aligarh's newer residential areas have grown along the bypass roads, where there's more space, greenery and quick access to the rest of the city. Here's a quick guide to the neighbourhoods where our current projects are."),
   ("h2", "Baraula Bypass"),
   ("p", "A green, open area with cleaner air, yet close to the city's landmarks. It's well connected towards Khurja and Delhi. <strong>Al Bilal Heights</strong> is here, about 3 km from Aligarh Muslim University, 3.5 km from JNMC hospital, 1 km from the market and 6 km from the railway station. Schools such as Al Barkat School, Ayesha Tarin and Islamic Mission School are nearby."),
   ("h2", "Manzoorgarhi Road"),
   ("p", "Just off the Anoopshahr Road near the flyover and Al-Barkaat School, this is a quieter residential pocket surrounded by greenery. <strong>Aligarh Luxury Apartment</strong> is opposite Palm Green Duplex, with a hospital and supermarket within walking distance and major schools within 1 km."),
   ("h2", "Delhi Bypass Road, near Monarch Apartment"),
   ("p", "A fast-developing stretch close to FM Tower and Al-Barkat, with easy access towards Patwari Ka Nagla, the Riding Club and the university area. <strong>SkyView</strong> faces a 72 ft wide bypass road here."),
   ("h2", "Chilkora, near Rainbow III"),
   ("p", "Ideal if you'd prefer a duplex to a flat. <strong>Ashiyana Greens Phase-II</strong> is behind Iqra Boys School, with 4-bedroom duplex homes in a gated layout."),
   ("note", "Not sure which area suits your family? Tell us where you work and where your children study, and we'll suggest the best fit."),
  ],
 },
]

IG_POSTS = [
 {
  "slug": "aster-villas-luxury-villas-aligarh",
  "title": "Aster Villas: luxury villas launching on Delhi Bypass Road, Aligarh",
  "excerpt": "An exclusive launch of 33 luxury villas of about 200 sq yards each, near Manjoor Garhi. Here's what the plans show.",
  "category": "Project guides", "date": "2026-12-18", "read": 3, "ig": "September 2025",
  "cover": "ig-aster-villas", "cover_alt": "Aster Villas luxury villas in Aligarh",
  "body": [
   ("p", "Not everyone wants a flat. For families who want their own front door, private terrace and parking at home, we announced the exclusive launch of <strong>Aster Villas</strong>, a gated community of luxury villas on the <strong>Delhi Bypass Road, near Manjoor Garhi, Aligarh</strong>."),
   ("h2", "The key facts"),
   ("table", ["", "Aster Villas"], [
     ["Home type", "Luxury villas (double-storey)"],
     ["Plot size", "About 200 sq yards per villa"],
     ["Plan", "33 units"],
     ["Location", "Delhi Bypass Road, Manjoor Garhi, Aligarh"],
   ]),
   ("img", "ig-aster-plan", "Ground and first floor plans of a 200 sq yard villa"),
   ("h2", "What the floor plans show"),
   ("ul", [
     "<strong>Ground floor:</strong> a covered car parking space at the entrance, a drawing room, a kitchen with dining area, a master bedroom with attached toilet and dressing area, a second bedroom, a backyard and a front lawn.",
     "<strong>First floor:</strong> two more bedrooms, a living area, a large terrace with a barbecue area and a sit-out balcony, plus a store room and dressing area.",
     "<strong>Inside the community:</strong> the layout plan shows the 33 plots arranged along internal roads, with landscaped green areas and space marked for future development.",
   ]),
   ("img", "ig-aster-layout", "Aster Villas layout plan: 33 units"),
   ("note", "Interested in Aster Villas? Call or WhatsApp us for the latest availability, prices and a site visit."),
  ],
 },
 {
  "slug": "types-of-real-estate-in-india",
  "title": "7 types of real estate in India: pros, cons and who each one suits",
  "excerpt": "Apartments, villas, land, shops, offices, agricultural and NA land, compared on risk, liquidity and time horizon.",
  "category": "Investing", "date": "2026-12-16", "read": 6, "ig": "December 2025",
  "cover": "ig-types", "cover_alt": "Types of real estate in India",
  "body": [
   ("p", "\"Real estate\" covers very different assets. A flat, a shop and a piece of farmland behave nothing alike when it comes to risk, rent or how quickly you can sell. Here's our quick guide to the main types, from our Instagram series."),
   ("h2", "At a glance"),
   ("table", ["Type", "Risk", "Liquidity", "Time horizon"], [
     ["Apartments", "Low", "Fast", "5–6 yrs"],
     ["Villas / row houses", "Medium", "Moderate", "5–8 yrs"],
     ["Land", "Medium", "Slow", "Long term"],
     ["NA land", "Medium–Low", "Moderate", "3–7 yrs"],
     ["Retail shops", "High", "Fast–Slow (location dependent)", "3–7 yrs"],
     ["Commercial offices", "Medium–High", "Slow–Moderate", "5–9 yrs"],
     ["Agricultural land", "Medium", "Very slow", "7–12 yrs"],
   ]),
   ("h2", "Apartments"),
   ("p", "<strong>Pros:</strong> easy to rent, high liquidity, low management. <strong>Cons:</strong> moderate returns, maintenance charges, limited customisation. <strong>Best for</strong> young professionals and retirees who want convenience. <strong>Common mistake:</strong> ignoring maintenance and the builder's reputation."),
   ("img", "ig-apartments", "Apartments: pros, cons and expert snapshot"),
   ("h2", "Villas and row houses"),
   ("p", "<strong>Pros:</strong> high appreciation, privacy and space. <strong>Cons:</strong> higher ticket size, costly upkeep, lower rental demand than flats. <strong>Best for</strong> lifestyle buyers and premium investors. <strong>Common mistake:</strong> ignoring upkeep costs and society rules."),
   ("h2", "Land"),
   ("p", "<strong>Pros:</strong> easy entry price, strong long-term growth, flexible future potential. <strong>Cons:</strong> slow resale, needs perfect paperwork, development cost later. <strong>Best for</strong> patient long-term investors, not for anyone who needs rental income now."),
   ("h2", "NA (non-agricultural) land"),
   ("p", "<strong>Pros:</strong> clear documentation, construction allowed, easier to get loans. <strong>Cons:</strong> higher cost, approval process, depends on infrastructure. <strong>Best for</strong> builders and end-users ready to construct. <strong>Common mistake:</strong> ignoring the plot's contour, road width and FAR rules."),
   ("h2", "Retail shops"),
   ("p", "<strong>Pros:</strong> the highest rent per sq ft, brand tenants, strong visibility. <strong>Cons:</strong> location decides everything, CAM charges, volatile in slow seasons, high initial investment. <strong>Best for</strong> high-footfall markets and brand leasing. <strong>Common mistake:</strong> ignoring footfall and visibility."),
   ("h2", "Commercial offices"),
   ("p", "<strong>Pros:</strong> stable tenants, long leases, strong rental yield. <strong>Cons:</strong> vacancy risk, high entry cost, sensitive to market cycles. <strong>Best for</strong> investors seeking long-term rental stability. <strong>Common mistake:</strong> ignoring tenant quality and lease tenure."),
   ("h2", "Agricultural land"),
   ("p", "<strong>Pros:</strong> low cost per acre, great for farmhouses, a generational asset. <strong>Cons:</strong> usage restrictions, limits on non-farmer buyers, NA conversion takes time. <strong>Best for</strong> farmstay and weekend-home buyers. <strong>Common mistake:</strong> ignoring zoning and local laws."),
   ("note", "Not sure which type fits your goals? Tell us your budget and time horizon, and we'll give you an honest view."),
  ],
 },
 {
  "slug": "steps-to-buy-your-home",
  "title": "Buying your first home? A simple step-by-step checklist",
  "excerpt": "From setting a budget to closing the deal: the seven steps every home buyer in Aligarh should follow.",
  "category": "Buyer guides", "date": "2026-12-14", "read": 4, "ig": "July 2024",
  "cover": "ig-steps", "cover_alt": "Ready to embark on your home-buying adventure",
  "body": [
   ("p", "Buying a home is one of the biggest decisions you'll make. Breaking it into clear steps makes it far less stressful. Here's the checklist from our Instagram series."),
   ("ol", [
     "<strong>Decide on a budget.</strong> Work out what you can comfortably pay, including the down payment, EMIs, GST, registry and stamp duty. Get your finances ready and check your credit score early.",
     "<strong>Pick a location.</strong> Think about your daily commute, schools, hospitals and markets. Location also drives resale value.",
     "<strong>Find the home.</strong> Know what you want: the number of bedrooms, the floor, parking and amenities. Visit shortlisted homes in person.",
     "<strong>Do your due diligence.</strong> Check the title, approvals such as the ADA-sanctioned map, the RERA registration where applicable, and the builder's track record.",
     "<strong>Make an offer.</strong> Compare similar homes so you know a fair price, and ask about payment plans and discounts.",
     "<strong>Arrange finance.</strong> Shop around for home loans and compare interest rates and EMIs before you commit.",
     "<strong>Finalise and close.</strong> Read the agreement carefully, get every cost in writing, and keep copies of all receipts and documents.",
   ]),
   ("note", "Use the EMI calculator on any of our project pages to estimate your monthly payments before you start."),
   ("h2", "Working with an advisor"),
   ("p", "You don't have to do it alone. We help with shortlisting, site visits, comparing projects and paperwork, at no pressure. <a href=\"/contact/\">Talk to us</a> whenever you're ready."),
  ],
 },
 {
  "slug": "real-estate-investing-dos-and-donts",
  "title": "Investing in real estate? The do's and don'ts nobody tells you",
  "excerpt": "Research thoroughly, set a clear budget and diversify. Don't overlook location, act in haste or skip legal checks.",
  "category": "Investing", "date": "2026-12-08", "read": 4, "ig": "February 2026",
  "cover": "ig-investing", "cover_alt": "Investing in real estate: what nobody tells you",
  "body": [
   ("p", "Property can be a great long-term investment, but only if you avoid a few common traps. Here are the do's and don'ts we shared on Instagram, along with the things to consider before you invest."),
   ("h2", "Do's"),
   ("ul", [
     "<strong>Research thoroughly.</strong> Study the property market, including trends, location potential and economic factors. Compare similar properties so you pay the right price and get the best return.",
     "<strong>Diversify your investments.</strong> Avoid putting all your money into a single property. Spread it across different property types to reduce risk.",
     "<strong>Set a clear budget.</strong> Cover the property cost, taxes, registration, maintenance and unforeseen expenses. A clear plan helps you avoid over-borrowing.",
   ]),
   ("img", "ig-dos", "Do: research thoroughly. Don't: overlook the location."),
   ("h2", "Don'ts"),
   ("ul", [
     "<strong>Don't overlook the location.</strong> Properties in well-connected areas near schools, hospitals and markets have better resale value and rental income.",
     "<strong>Don't act in haste.</strong> Avoid impulsive decisions driven by emotion or pressure. Take time to evaluate every aspect of the deal.",
     "<strong>Don't skip legal checks.</strong> Make sure the property has a clear legal title and is free from disputes. Check approvals, compliance with regulations and the authenticity of documents.",
   ]),
   ("h2", "Seven things to consider before you invest"),
   ("ol", ["Location", "Type of property", "Budget and payment plan", "Purpose of investment: to live in, rent out or resell", "Valuation of the property", "Background check of the seller and the property", "Real estate laws and government approvals"]),
   ("note", "Want a second opinion on a property you're considering? Call us to schedule a visit."),
  ],
 },
 {
  "slug": "top-amenities-to-look-for-in-an-apartment",
  "title": "Top 6 amenities to look for in an apartment before you buy",
  "excerpt": "Security, parking, power backup, greenery, a fitness centre and a kids' zone, and why each one matters.",
  "category": "Buyer guides", "date": "2026-11-24", "read": 3, "ig": "November 2024",
  "cover": "ig-amenities", "cover_alt": "Top six amenities you must look for in an apartment",
  "body": [
   ("p", "Amenities make a big difference to daily life, and to resale value later. These are the six we always tell buyers to look for."),
   ("ol", [
     "<strong>Security:</strong> a gated entry, guards and CCTV coverage of entrances, lifts and parking. Layered security gives families real peace of mind.",
     "<strong>Parking space:</strong> covered or basement parking for every flat, so you're never hunting for space or leaving your car in the sun.",
     "<strong>Power backup:</strong> especially for lifts, water pumps and common areas, so daily life doesn't stop during power cuts.",
     "<strong>Greenery:</strong> open, green surroundings for cleaner air and a calmer environment.",
     "<strong>Fitness centre:</strong> a gym or space to stay active without leaving home.",
     "<strong>Kids' zone:</strong> a safe play area for children inside the society.",
   ]),
   ("note", "Make a simple checklist of these six and tick them off at every site visit. It makes comparing projects much easier."),
  ],
 },
 {
  "slug": "benefits-of-working-with-a-real-estate-advisor",
  "title": "4 benefits of working with a real estate advisor",
  "excerpt": "Expert knowledge, negotiation skill, time saved and peace of mind: why a good advisor is worth having on your side.",
  "category": "Buyer guides", "date": "2026-11-16", "read": 3, "ig": "January 2025",
  "cover": "ig-realtors", "cover_alt": "4 key benefits of working with realtors",
  "body": [
   ("p", "You can search for a home on your own, but a good advisor makes the process faster, safer and often cheaper. Here are the four benefits we shared on Instagram."),
   ("ol", [
     "<strong>Expert knowledge.</strong> Advisors know the market and the buying or selling process well. They help you avoid mistakes and make the best decision for your needs.",
     "<strong>Negotiation skill.</strong> Skilled negotiators can get you the best possible price and protect your interests throughout the deal.",
     "<strong>Time saving.</strong> An advisor handles the paperwork and logistics, so you can focus on finding the right home and getting your finances in order.",
     "<strong>Peace of mind.</strong> Knowing a qualified professional is on your side means you can be confident everything is handled correctly.",
   ]),
   ("note", "At Qasswa Buildtech, our advice is free for buyers. Tell us what you're looking for and we'll shortlist honestly."),
  ],
 },
 {
  "slug": "how-to-sell-your-home-faster",
  "title": "Selling your home? 4 ways to sell it faster",
  "excerpt": "Price it right, stage it well, invest in good photos and work with an experienced agent.",
  "category": "Selling", "date": "2026-11-05", "read": 3, "ig": "May 2024",
  "cover": "ig-sell", "cover_alt": "4 ways to reduce your home's time on the market",
  "body": [
   ("p", "A home that sits on the market for months often ends up selling for less. These four steps help you attract serious buyers quickly."),
   ("ol", [
     "<strong>Price it right.</strong> Compare recent sales of similar homes nearby. An overpriced home puts buyers off from the start.",
     "<strong>Stage your home.</strong> Declutter, repair small defects, and make rooms bright and clean so buyers can picture themselves living there.",
     "<strong>Invest in professional photography.</strong> Most buyers first see your home online. Good photos and a short video get far more enquiries.",
     "<strong>Hire an experienced real estate agent.</strong> An agent brings ready buyers, handles negotiations and paperwork, and helps you close faster.",
   ]),
   ("p", "Verified documents also make resale easier: keep your title papers, approvals and receipts organised before you list."),
   ("note", "Want to sell your flat, plot or duplex in Aligarh? We market properties to the right buyers. <a href=\"/contact/\">Get in touch</a>."),
  ],
 },
]
POSTS = sorted(POSTS + IG_POSTS, key=lambda b: b["date"], reverse=True)

# Blog is kept separate from projects (founder's request): project-specific articles are not published.
POSTS = [b for b in POSTS if b["slug"] not in ("aster-villas-luxury-villas-aligarh", "aligarh-neighbourhood-guide")]
