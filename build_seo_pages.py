#!/usr/bin/env python3
"""Generate SEO service + location pages for Hill City Movers.

Run from the project root:  python3 build_seo_pages.py
Outputs: services/<slug>/index.html, locations/<slug>/index.html,
sitemap.xml, robots.txt
"""
import os, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://hill-city-movers.vercel.app"  # update when custom domain is live
PHONE_DISPLAY = "(434) 221-3352"
PHONE_HREF = "tel:+14342213352"
EMAIL = "Cam7804682@icloud.com"

SERVICES = {
    "local-moving": {
        "nav": "Local moves",
        "title": "Local Moving in Lynchburg, VA | Hill City Movers",
        "meta": "Full-service local movers in Lynchburg, VA. Upfront quotes, punctual crews, careful hands — no hidden fees. Call (434) 221-3352 for a free same-day quote.",
        "h1": "Local moving in Lynchburg, done right",
        "sub": "Full-service local moves across Lynchburg and surrounding counties. We load, haul, and place everything where you want it — for the price we quoted, not a dollar more.",
        "body": """
<h2>Full-service local moves, start to finish</h2>
<p>A local move sounds simple until moving day arrives — the couch that won't turn the corner, the truck that shows up late, the bill that grew three new line items overnight. Hill City Movers exists to make the whole day boring, in the best way. We show up on time, load carefully, drive safely, and put everything exactly where you want it in your new place.</p>
<p>Because we're based right here in Lynchburg, there's no dispatch center three states away and no franchise playbook. You talk to the crew that actually does the work.</p>
<h2>What's included in every local move</h2>
<ul>
<li><strong>Furniture protection</strong> — blankets, shrink wrap, and padding on every piece, not just the expensive ones.</li>
<li><strong>Home protection</strong> — we watch floors, walls, banisters, and door frames at both addresses.</li>
<li><strong>Smart loading</strong> — tight, strapped, no-shift packing that uses every inch of the truck.</li>
<li><strong>Placement, not dumping</strong> — boxes go to the rooms they're labeled for, beds get reassembled.</li>
<li><strong>An upfront price</strong> — quoted before we roll, honored when we're done.</li>
</ul>
<h2>How pricing works</h2>
<p>Tell us what you're moving, where, and when. We'll quote a clear, all-in price — usually the same day you ask. If the job matches what you described, that's exactly what you pay. No fuel surcharges, no stair fees, no surprises invented on your doorstep.</p>
<h2>Moving within Lynchburg or nearby?</h2>
<p>Most of our local moves run within Lynchburg city limits or between Lynchburg and the surrounding towns — Forest, Madison Heights, Timberlake, Bedford, Amherst, and the rest of the region. Crosstown or cross-county, the same crew and the same standard shows up.</p>
""",
    },
    "loading-unloading": {
        "nav": "Loading & unloading",
        "title": "Loading & Unloading Help in Lynchburg, VA | Hill City Movers",
        "meta": "Labor-only moving help in Lynchburg, VA. We load or unload your rental truck, trailer, or storage container — careful, fast, and priced by the hour. Call (434) 221-3352.",
        "h1": "Loading & unloading help, priced by the hour",
        "sub": "Renting the truck yourself? Smart. Hire our crew for the part that actually breaks backs — careful loading, smart stacking, and safe unloading.",
        "body": """
<h2>Labor-only moving help in Lynchburg</h2>
<p>Plenty of moves don't need a full-service company — they need two or three strong, careful people who know how to pack a truck so nothing shifts on I-460. If you've rented a moving truck, trailer, or portable storage container, Hill City Movers will handle the loading, the unloading, or both.</p>
<p>You save money by driving yourself. You save your back — and your furniture — by letting us do the lifting.</p>
<h2>What we load and unload</h2>
<ul>
<li><strong>Rental trucks</strong> — U-Haul, Penske, Budget, box trucks of any size.</li>
<li><strong>Portable containers</strong> — PODS, U-Box, Pack-Rat, and storage trailers.</li>
<li><strong>Storage units</strong> — into them, out of them, or reorganized inside them.</li>
<li><strong>Single heavy items</strong> — the safe, the piano, the sleeper sofa going down two flights.</li>
</ul>
<h2>Why the loading matters more than the driving</h2>
<p>Almost all moving damage happens in two moments: how it's carried and how it's packed. An experienced loader builds tiers, distributes weight, pads the contact points, and straps every section. That's the difference between arriving with furniture and arriving with firewood. Our crews load every truck as if we were driving it ourselves.</p>
<h2>Simple hourly pricing</h2>
<p>Labor-only work is quoted by the hour with a clear minimum, told to you upfront. No travel-fee ambushes, no rounding games. Tell us the truck size and what's going in it, and we'll tell you what it costs.</p>
""",
    },
    "apartment-moving": {
        "nav": "Apartment moves",
        "title": "Apartment Movers in Lynchburg, VA | Hill City Movers",
        "meta": "Apartment moving specialists in Lynchburg, VA. Stairs, elevators, tight hallways, parking rules — handled. Upfront pricing, deposit-safe moves. Call (434) 221-3352.",
        "h1": "Apartment moves without the drama",
        "sub": "Stairs, elevators, loading docks, tight hallways, picky property managers — we move people in and out of Lynchburg apartments every week.",
        "body": """
<h2>Apartment moving is its own skill</h2>
<p>Moving a three-bedroom house is heavy work. Moving a third-floor apartment is heavy work plus logistics: elevator reservations, loading-zone time limits, staircase turns measured in inches, and a security deposit riding on the condition of every wall and door frame you pass.</p>
<p>Hill City Movers handles apartment moves across Lynchburg — from downtown lofts to complexes off Wards Road, Timberlake Road, and Old Forest Road — and we've seen every stairwell trick there is.</p>
<h2>Built for apartment logistics</h2>
<ul>
<li><strong>Stairs and elevators</strong> — no stair-count surcharges invented on the spot; it's all in the quote.</li>
<li><strong>Deposit protection</strong> — door frames, hallway corners, and floors padded at both ends.</li>
<li><strong>Building rules</strong> — certificates, time windows, and loading-dock etiquette handled without fuss.</li>
<li><strong>Student moves</strong> — quick, affordable turnarounds around Liberty, Randolph, and Lynchburg's other campuses.</li>
<li><strong>Small-load friendly</strong> — studios and one-bedrooms are welcome, not a nuisance.</li>
</ul>
<h2>In and out fast — without cutting corners</h2>
<p>Apartment moves reward speed done carefully: fewer trips up the stairs because the load was planned, not because anyone ran. We wrap furniture in the apartment, not the hallway, and we stage boxes so the elevator does the work.</p>
<h2>Upfront quotes for apartment moves</h2>
<p>Tell us the floor, the access, and what you own. The quote you get covers the real conditions of your building — which means it doesn't change when we see the stairs.</p>
""",
    },
    "house-moving": {
        "nav": "House moves",
        "title": "House Movers in Lynchburg, VA | Hill City Movers",
        "meta": "Whole-home movers in Lynchburg, VA. Padded, wrapped, floor-protected house moves with beds reassembled before we leave. Upfront pricing. Call (434) 221-3352.",
        "h1": "Whole-house moves, handled like our own",
        "sub": "From bungalows in Rivermont to four-bedrooms in Boonsboro — padded furniture, protected floors, and beds reassembled before we say goodbye.",
        "body": """
<h2>Moving a whole house is a system, not a sprint</h2>
<p>A house move done well is choreography: rooms staged in the right order, furniture broken down before the truck arrives, the load built so the first things off are the first things you need. Hill City Movers brings that system to every home move in Lynchburg and the surrounding counties.</p>
<h2>What a Hill City house move includes</h2>
<ul>
<li><strong>Full furniture prep</strong> — blankets and shrink wrap on every piece; mattresses bagged, not bare.</li>
<li><strong>Home protection at both ends</strong> — floor runners, door-frame padding, banister care.</li>
<li><strong>Disassembly and reassembly</strong> — beds, tables, and the furniture that never fits through doors whole.</li>
<li><strong>Room-by-room placement</strong> — labeled boxes land in the rooms they belong to.</li>
<li><strong>A crew that communicates</strong> — you always know what's loaded, what's next, and when we'll arrive.</li>
</ul>
<h2>Sized and priced honestly</h2>
<p>We quote house moves after real questions — bedrooms, appliances, garage, attic, anything unusual — so the number is accurate the first time. If the job matches what you told us, the price doesn't move. That's the whole point of an upfront quote.</p>
<h2>Local knowledge helps</h2>
<p>Lynchburg houses have personalities: steep Rivermont driveways, College Hill staircases, Boonsboro basements, new-build cul-de-sacs out toward Forest. A local crew that has moved all of them plans your day accordingly — and finishes it on schedule.</p>
""",
    },
}

LOCATIONS = {
    "lynchburg-va": {
        "name": "Lynchburg",
        "title": "Movers in Lynchburg, VA | Hill City Movers",
        "meta": "Locally owned movers in Lynchburg, VA. Local moves, apartments, houses, and loading help with upfront pricing and no hidden fees. Call (434) 221-3352.",
        "h1": "Your hometown movers in Lynchburg, VA",
        "sub": "We live here, we work here, and we move the Hill City every week — downtown, Rivermont, Boonsboro, Wyndhurst, and everywhere between.",
        "blurb": """
<h2>Lynchburg movers who actually know Lynchburg</h2>
<p>Every Lynchburg neighborhood moves a little differently. Downtown lofts come with elevators and loading zones. Rivermont and College Hill bring narrow staircases and steep grades. Wyndhurst and Cornerstone are all about timing the cul-de-sac. Student season around the campuses turns August into a sprint. We've moved all of it — which is why our quotes are accurate and our days run on schedule.</p>
<h2>Every service, one local crew</h2>
<p>Full-service <a href="/services/local-moving/">local moves</a>, <a href="/services/apartment-moving/">apartment moves</a>, <a href="/services/house-moving/">whole-house moves</a>, and <a href="/services/loading-unloading/">labor-only loading help</a> — all with the same upfront pricing and the same careful hands.</p>
<h2>Why neighbors choose Hill City</h2>
<ul>
<li><strong>Upfront quotes</strong> — the number we give you is the number you pay.</li>
<li><strong>Punctual crews</strong> — your moving day runs on a schedule, so do we.</li>
<li><strong>Careful handling</strong> — furniture padded and wrapped, floors and door frames protected.</li>
<li><strong>7 days a week</strong> — weekends and short-notice moves welcome.</li>
</ul>
""",
    },
    "forest-va": {
        "name": "Forest",
        "title": "Movers in Forest, VA | Hill City Movers",
        "meta": "Moving to or from Forest, VA? Hill City Movers serves the Route 221 corridor with upfront pricing, careful crews, and no hidden fees. Call (434) 221-3352.",
        "h1": "Movers serving Forest, VA",
        "sub": "One of the fastest-growing communities in the region deserves movers who keep up — upfront quotes, careful crews, and on-time arrivals along the whole Route 221 corridor.",
        "blurb": """
<h2>Moving in and out of Forest</h2>
<p>Forest is where a lot of Lynchburg-area families are headed — new neighborhoods off Route 221, established streets near Graves Mill, and homes tucked along Perrowville Road. We handle the full route: Lynchburg to Forest, Forest to Forest, and everything the growth out here creates, from first apartments to forever homes.</p>
<h2>New construction is our comfort zone</h2>
<p>New-build moves come with their own rules — fresh floors that need protecting, sod that can't take a truck tire, garages that become staging areas. Our crews treat a brand-new Forest house like it's still on the builder's punch list, because scuffing a two-week-old floor is not how anyone wants to start homeownership.</p>
<h2>Services we bring to Forest</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — padded, wrapped, floor-protected, beds reassembled.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — across town or across the county line.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — for the DIY truck or storage container.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — deposits protected, stairs no problem.</li>
</ul>
""",
    },
    "madison-heights-va": {
        "name": "Madison Heights",
        "title": "Movers in Madison Heights, VA | Hill City Movers",
        "meta": "Hill City Movers serves Madison Heights, VA — just across the James. Local moves, houses, apartments, and loading help with upfront pricing. Call (434) 221-3352.",
        "h1": "Movers serving Madison Heights, VA",
        "sub": "Right across the James River from home base — we're in Madison Heights constantly, and the bridge has never added a dollar to anyone's quote.",
        "blurb": """
<h2>Just across the river, never an upcharge</h2>
<p>Madison Heights sits minutes from our home base — straight up Route 29 Business and over the James. For some companies that river crossing magically becomes a "travel fee." For us it's a five-minute drive we make constantly, moving families along Amelon Road, Winesap, and the neighborhoods off Route 163.</p>
<h2>Every kind of move in Amherst County's front porch</h2>
<p>Madison Heights mixes long-time family homes, rentals, and new arrivals — so our work here runs the full range: <a href="/services/house-moving/">whole-house moves</a>, <a href="/services/apartment-moving/">apartment turnarounds</a>, <a href="/services/loading-unloading/">storage-unit loads</a>, and <a href="/services/local-moving/">crosstown moves</a> into and out of Lynchburg.</p>
<h2>What you can count on</h2>
<ul>
<li><strong>The quote is the price</strong> — no bridge tolls, fuel fees, or fine print.</li>
<li><strong>Careful crews</strong> — furniture padded, floors protected, walls respected.</li>
<li><strong>Flexible scheduling</strong> — 7 days a week, short-notice welcome.</li>
</ul>
""",
    },
    "timberlake-va": {
        "name": "Timberlake",
        "title": "Movers in Timberlake, VA | Hill City Movers",
        "meta": "Movers for Timberlake and the Route 460 corridor in Campbell County. Upfront pricing, careful crews, no hidden fees. Call Hill City Movers at (434) 221-3352.",
        "h1": "Movers serving Timberlake, VA",
        "sub": "From Timberlake Road to the lake neighborhoods and the 460 corridor — local movers with upfront quotes and careful hands.",
        "blurb": """
<h2>Timberlake and the 460 corridor</h2>
<p>Timberlake is one of those places that's five minutes from everything — which is exactly how our crews treat it. Homes off Timberlake Road, the neighborhoods around the lake itself, and the stretch along Route 460 toward Lynchburg are all part of our weekly routine.</p>
<h2>Lake-area moves need a little extra care</h2>
<p>Sloped driveways, walk-out basements, and docks' worth of outdoor gear are normal here. We plan for the hill before the truck arrives, pad the stair rails, and treat the grill, the kayaks, and the patio set like furniture — because replacing them isn't cheap either.</p>
<h2>Services for Timberlake</h2>
<ul>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — Timberlake to anywhere in the region.</li>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — full-home service with room-by-room placement.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — rental trucks and containers.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — fast, deposit-safe turnarounds.</li>
</ul>
""",
    },
    "amherst-va": {
        "name": "Amherst",
        "title": "Movers in Amherst, VA | Hill City Movers",
        "meta": "Moving in Amherst, VA? Hill City Movers covers the town and county — houses, apartments, and loading help with upfront pricing. Call (434) 221-3352.",
        "h1": "Movers serving Amherst, VA",
        "sub": "Up Route 29 to the town of Amherst and the county around it — same careful crew, same upfront price, no distance drama.",
        "blurb": """
<h2>Town and county, covered</h2>
<p>The town of Amherst and the countryside around it — Sweet Briar's edge, Route 60 toward the mountains, and the farms and family homes in between — are a quick run up 29 for our crews. Rural moves are welcome here: long gravel driveways and detached outbuildings don't scare us, they just go in the plan.</p>
<h2>Rural moves, planned properly</h2>
<p>Country properties come with real logistics: where the truck can actually park, how far the carry is, what lives in the barn versus the basement. We ask those questions during the quote — not on your driveway — so the price and the schedule hold up.</p>
<h2>What we do in Amherst</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House & farmhouse moves</strong></a> — every piece padded and placed.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — Amherst to Lynchburg and back again.</li>
<li><a href="/services/loading-unloading/"><strong>Loading help</strong></a> — trucks, trailers, and containers.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — in-town units and college-area rentals.</li>
</ul>
""",
    },
    "rustburg-va": {
        "name": "Rustburg",
        "title": "Movers in Rustburg, VA | Hill City Movers",
        "meta": "Hill City Movers serves Rustburg and central Campbell County. Houses, apartments, and labor-only help with upfront pricing. Call (434) 221-3352.",
        "h1": "Movers serving Rustburg, VA",
        "sub": "Campbell County's seat gets the same treatment as the big city — punctual crews, upfront quotes, and careful hands.",
        "blurb": """
<h2>Moving in Rustburg and central Campbell County</h2>
<p>Rustburg sits an easy drive down Route 501 from Lynchburg, and we cover it like home turf — the town itself, the roads out toward Concord and Evington, and the family properties that have been in Campbell County for generations.</p>
<h2>Small-town moves, done personally</h2>
<p>A lot of Rustburg moves are personal ones: the family home changing hands, a parent downsizing, a first house after years of renting in Lynchburg. Those moves carry more than furniture. We treat them that way — careful with the china cabinet, patient with the decisions, honest about the price.</p>
<h2>Services for Rustburg</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — full-service, start to finish.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — anywhere in the county or region.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — hourly labor for DIY moves.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — quick and deposit-safe.</li>
</ul>
""",
    },
    "bedford-va": {
        "name": "Bedford",
        "title": "Movers in Bedford, VA | Hill City Movers",
        "meta": "Movers for Bedford, VA and the 460 corridor between Lynchburg and the Peaks. Upfront pricing, careful crews. Call Hill City Movers at (434) 221-3352.",
        "h1": "Movers serving Bedford, VA",
        "sub": "Halfway to the Peaks and fully in our service area — Bedford moves get the same upfront quote and the same careful crew.",
        "blurb": """
<h2>Bedford is worth the drive — and the drive is free</h2>
<p>Bedford sits a straight shot down Route 460, between Lynchburg and the Peaks of Otter, and it's firmly inside our everyday service area. Centertown streets, established neighborhoods, and the growing stretch back toward Forest and Goode — we quote them all the same way: one upfront price, no mileage surprises.</p>
<h2>Mountain-view moves, valley-level prices</h2>
<p>Bedford properties love their views, which often means slopes, steps, and long walks from truck to door. We scout that during the quote so moving day is planned, not improvised. Your furniture takes the careful route even when the driveway doesn't offer one.</p>
<h2>Services for Bedford</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — padded, protected, reassembled.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — Bedford to Lynchburg, Forest, and beyond.</li>
<li><a href="/services/loading-unloading/"><strong>Loading help</strong></a> — for rental trucks and containers.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — efficient and careful.</li>
</ul>
""",
    },
    "appomattox-va": {
        "name": "Appomattox",
        "title": "Movers in Appomattox, VA | Hill City Movers",
        "meta": "Hill City Movers serves Appomattox, VA along the Route 460 corridor east of Lynchburg. Upfront pricing, careful crews, no hidden fees. Call (434) 221-3352.",
        "h1": "Movers serving Appomattox, VA",
        "sub": "East on 460 to where history lives — we move Appomattox families with the same upfront pricing and careful hands as everywhere else.",
        "blurb": """
<h2>Serving Appomattox and the 460 East corridor</h2>
<p>Appomattox is an easy eastbound run for our crews — the town, the courthouse area, and the homes spread along Route 460 and Route 24. Whether you're moving into town, out to Lynchburg, or just across the county, the trip is part of the quote, not an add-on.</p>
<h2>Older homes deserve experienced hands</h2>
<p>Appomattox has real history in its housing stock: narrow doorways, original staircases, plaster walls that don't forgive a careless corner. Our crews pad the house as carefully as the furniture — because in an older home, both are irreplaceable.</p>
<h2>Services for Appomattox</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — careful with every era of home.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — town, county, and region-wide.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — hourly help for DIY moves.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — quick, tidy, deposit-safe.</li>
</ul>
""",
    },
    "concord-va": {
        "name": "Concord",
        "title": "Movers in Concord, VA | Hill City Movers",
        "meta": "Movers for Concord, VA on the 460 corridor between Lynchburg and Appomattox. Upfront quotes, careful crews. Call Hill City Movers at (434) 221-3352.",
        "h1": "Movers serving Concord, VA",
        "sub": "On the 460 corridor between Lynchburg and Appomattox, Concord moves are a regular stop on our schedule.",
        "blurb": """
<h2>Concord's corridor is our commute</h2>
<p>Concord sits right on our eastbound route, which means moves here schedule easily and price honestly — no minimum-distance games for being "out of town." Homes along 460, Village Highway, and the rural roads between Campbell and Appomattox counties are all familiar territory.</p>
<h2>Country space, city standards</h2>
<p>Concord properties tend to have room to breathe — bigger yards, outbuildings, the extra freezer in the garage. More to move isn't a problem; it's just a longer checklist, walked through during your quote so nothing is discovered on moving day.</p>
<h2>Services for Concord</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — full-service and fully protected.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — along 460 and across the region.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — trucks, trailers, containers.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — handled fast and carefully.</li>
</ul>
""",
    },
    "evington-va": {
        "name": "Evington",
        "title": "Movers in Evington, VA | Hill City Movers",
        "meta": "Hill City Movers serves Evington and southern Campbell County. House moves, loading help, and local moves with upfront pricing. Call (434) 221-3352.",
        "h1": "Movers serving Evington, VA",
        "sub": "Southern Campbell County's quiet roads are on our map — with the same upfront quote we give every neighbor.",
        "blurb": """
<h2>Evington and southern Campbell County</h2>
<p>Evington's mix of countryside, family land, and homes tucked off Route 29 South makes for peaceful living — and for moves that reward a crew willing to plan. Long driveways, gravel lanes, and properties without a straight shot to the front door are standard here, and standard for us.</p>
<h2>We quote the property, not just the furniture</h2>
<p>The difference between a smooth rural move and a chaotic one is the site plan: where the truck parks, how far the carry runs, what the weather does to the lane. We sort that out when we quote, so the price you hear survives contact with reality.</p>
<h2>Services for Evington</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — every piece padded and placed.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — south county to anywhere in the region.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — hourly, honest, careful.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — for the in-town chapters of life.</li>
</ul>
""",
    },
    "monroe-va": {
        "name": "Monroe",
        "title": "Movers in Monroe, VA | Hill City Movers",
        "meta": "Movers for Monroe, VA in Amherst County along Route 29 North. Upfront pricing, careful local crews. Call Hill City Movers at (434) 221-3352.",
        "h1": "Movers serving Monroe, VA",
        "sub": "North on 29 through Amherst County — Monroe moves are close to home and priced like it.",
        "blurb": """
<h2>Monroe is minutes from our morning coffee</h2>
<p>Monroe sits just north of Madison Heights on Route 29, which puts it comfortably inside our everyday radius. Homes along the highway, the older streets near the rail line, and the country roads reaching toward the Blue Ridge foothills — we move them all with the same one-price quote.</p>
<h2>Small community, full service</h2>
<p>Being a smaller community shouldn't mean fewer options. Monroe gets our whole menu: <a href="/services/house-moving/">full house moves</a>, <a href="/services/local-moving/">local moves</a> into Lynchburg and beyond, <a href="/services/loading-unloading/">labor-only loading help</a>, and <a href="/services/apartment-moving/">apartment moves</a> — every one with padded furniture, protected floors, and an on-time crew.</p>
<h2>Why Monroe calls Hill City</h2>
<ul>
<li><strong>Upfront quotes</strong> — the number never changes after the fact.</li>
<li><strong>Local crew</strong> — we know 29 North like a driveway.</li>
<li><strong>7 days a week</strong> — weekends included, short notice welcome.</li>
</ul>
""",
    },
    "goode-va": {
        "name": "Goode",
        "title": "Movers in Goode, VA | Hill City Movers",
        "meta": "Hill City Movers serves Goode, VA between Forest and Bedford. House moves, local moves, and loading help with upfront pricing. Call (434) 221-3352.",
        "h1": "Movers serving Goode, VA",
        "sub": "Between Forest and Bedford on the 221 corridor — Goode moves are squarely inside our home range.",
        "blurb": """
<h2>Right between Forest and Bedford — right in our lane</h2>
<p>Goode occupies the pretty stretch of Route 221 where Bedford County starts rolling toward the Peaks. It's a corridor we drive constantly for Forest and Bedford moves, so adding a Goode stop is home-field routine: no distance fees, no scheduling gymnastics.</p>
<h2>Acreage moves are welcome here</h2>
<p>Homes in Goode often come with land — and land comes with barns, sheds, workshops, and the equipment that fills them. We'll move the house and the outbuildings' worth of life around it, planned during your quote so the day runs like a checklist instead of a scramble.</p>
<h2>Services for Goode</h2>
<ul>
<li><a href="/services/house-moving/"><strong>House moves</strong></a> — full-service, carefully protected.</li>
<li><a href="/services/local-moving/"><strong>Local moves</strong></a> — along 221 and everywhere nearby.</li>
<li><a href="/services/loading-unloading/"><strong>Loading & unloading</strong></a> — trucks, trailers, containers.</li>
<li><a href="/services/apartment-moving/"><strong>Apartment moves</strong></a> — easy in, easy out.</li>
</ul>
""",
    },
}


def header_html():
    return f"""  <header class="site-header" id="header">
    <div class="container header-inner">
      <a href="/" class="brand">
        <img src="/assets/logo.png" alt="Hill City Movers badge logo" class="brand-mark">
        <span class="brand-text">
          <span class="brand-name">Hill City Movers</span>
          <span class="brand-tag">Lynchburg, Virginia</span>
        </span>
      </a>
      <nav class="site-nav" id="nav">
        <a href="/#services">Services</a>
        <a href="/#process">Process</a>
        <a href="/#why">Why Us</a>
        <a href="/#areas">Service Area</a>
        <a href="/#faq">FAQ</a>
      </nav>
      <div class="header-actions">
        <a href="{PHONE_HREF}" class="header-phone">
          <svg viewBox="0 0 24 24" class="icon-sm" aria-hidden="true"><path d="M6.6 3.2c.5-.1 1 .1 1.3.6l1.6 2.7c.3.5.2 1.1-.2 1.5l-1.2 1.2c.9 1.8 2.9 3.8 4.7 4.7l1.2-1.2c.4-.4 1-.5 1.5-.2l2.7 1.6c.5.3.7.8.6 1.3l-.5 2.3c-.1.6-.7 1-1.3 1-8 .2-14.7-6.5-14.5-14.5 0-.6.4-1.2 1-1.3l2.3-.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>
          <span>{PHONE_DISPLAY}</span>
        </a>
        <a href="/#quote" class="btn btn-lime btn-header">Get a Free Quote <span class="btn-arrow" aria-hidden="true">&#8599;</span></a>
        <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>"""


def footer_html():
    return f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-card">
        <span class="footer-tape footer-tape-left" aria-hidden="true"></span>
        <span class="footer-tape footer-tape-right" aria-hidden="true"></span>
        <div class="footer-grid">
          <div class="footer-brand">
            <img src="/assets/logo.png" alt="Hill City Movers badge logo" class="footer-logo">
            <p class="footer-blurb">Locally owned and operated movers serving Lynchburg, Virginia and surrounding areas. Reliable &#9733; Affordable.</p>
          </div>
          <div class="footer-col">
            <h3>Services</h3>
            <ul>
              <li><a href="/services/local-moving/">Local moves</a></li>
              <li><a href="/services/loading-unloading/">Loading &amp; unloading</a></li>
              <li><a href="/services/apartment-moving/">Apartment moves</a></li>
              <li><a href="/services/house-moving/">House moves</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h3>Company</h3>
            <ul>
              <li><a href="/#why">Why Hill City</a></li>
              <li><a href="/#process">How it works</a></li>
              <li><a href="/#areas">Service area</a></li>
              <li><a href="/#faq">FAQ</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h3>Contact</h3>
            <ul>
              <li><a href="{PHONE_HREF}">{PHONE_DISPLAY}</a></li>
              <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
              <li>Lynchburg, VA 24502</li>
              <li>Open 7 days a week</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="footer-bottom-inner">
        <span>&copy; <span id="year">2026</span> Hill City Movers. All rights reserved.</span>
        <nav class="footer-bottom-links">
          <a href="/services/local-moving/">Services</a>
          <a href="/#quote">Free quote</a>
          <a href="#top">Back to top</a>
        </nav>
        <a class="footer-social" href="https://www.facebook.com/people/Hill-City-Movers/61590689221540/" target="_blank" rel="noopener" aria-label="Hill City Movers on Facebook">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-7h2.6l.4-3h-3V9.1c0-.9.3-1.6 1.6-1.6H16.7V4.8c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4V11H8v3h2.5v7z" fill="currentColor"/></svg>
        </a>
      </div>
    </div>
  </footer>

  <div class="mobile-callbar">
    <a href="{PHONE_HREF}" class="btn btn-green">Call Now</a>
    <a href="/#quote" class="btn btn-lime">Free Quote</a>
  </div>"""


def aside_html(kind):
    if kind == "service":
        links = "".join(
            f'<li><a href="/services/{slug}/">{data["nav"]}</a></li>'
            for slug, data in SERVICES.items()
        )
        list_title = "All services"
    else:
        links = "".join(
            f'<li><a href="/locations/{slug}/">Movers in {data["name"]}, VA</a></li>'
            for slug, data in LOCATIONS.items()
        )
        list_title = "Areas we serve"
    return f"""        <aside class="page-aside">
          <div class="aside-card aside-cta">
            <h3>Get a free quote</h3>
            <p>Same-day replies. The quote you get is the price you pay.</p>
            <a href="/#quote" class="btn btn-lime">Request a Quote <span class="btn-arrow" aria-hidden="true">&#8599;</span></a>
            <a href="{PHONE_HREF}" class="aside-phone">{PHONE_DISPLAY}</a>
          </div>
          <div class="aside-card">
            <h3>{list_title}</h3>
            <ul>{links}</ul>
          </div>
        </aside>"""


def page_html(*, title, meta, h1, sub, body, canonical, breadcrumb_label, aside_kind, jsonld, crosslinks):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(meta)}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" type="image/png" href="/assets/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/styles.css">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(meta)}">
  <meta property="og:type" content="website">
  <script type="application/ld+json">{jsonld}</script>
</head>
<body>

{header_html()}

  <main id="top">
    <section class="page-hero">
      <div class="container">
        <div class="page-hero-card">
          <nav class="breadcrumbs" aria-label="Breadcrumb">
            <a href="/">Home</a><span class="sep">/</span><span>{html.escape(breadcrumb_label)}</span>
          </nav>
          <h1>{h1}</h1>
          <p class="page-hero-sub">{sub}</p>
          <div class="page-hero-ctas">
            <a href="/#quote" class="btn btn-lime btn-lg">Get a Quote <span class="btn-arrow" aria-hidden="true">&#8599;</span></a>
            <a href="{PHONE_HREF}" class="btn btn-hero-ghost btn-lg">{PHONE_DISPLAY}</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container page-layout">
        <article class="prose">
{body}
        </article>
{aside_html(aside_kind)}
      </div>
    </section>

    <section class="section page-crosslinks" style="padding-top:0">
      <div class="container">
{crosslinks}
      </div>
    </section>
  </main>

{footer_html()}

  <script src="/js/main.js"></script>
</body>
</html>
"""


def service_jsonld(slug, data):
    return (
        '{"@context":"https://schema.org","@type":"Service",'
        f'"name":"{data["nav"]}","serviceType":"{data["nav"]}",'
        '"provider":{"@type":"MovingCompany","name":"Hill City Movers",'
        f'"telephone":"+1-434-221-3352","email":"{EMAIL}",'
        '"address":{"@type":"PostalAddress","addressLocality":"Lynchburg","addressRegion":"VA","postalCode":"24502","addressCountry":"US"}},'
        '"areaServed":"Lynchburg VA and surrounding areas",'
        f'"url":"{BASE_URL}/services/{slug}/"}}'
    )


def location_jsonld(slug, data):
    return (
        '{"@context":"https://schema.org","@type":"MovingCompany",'
        f'"name":"Hill City Movers","telephone":"+1-434-221-3352","email":"{EMAIL}",'
        '"address":{"@type":"PostalAddress","addressLocality":"Lynchburg","addressRegion":"VA","postalCode":"24502","addressCountry":"US"},'
        f'"areaServed":{{"@type":"City","name":"{data["name"]}, VA"}},'
        f'"url":"{BASE_URL}/locations/{slug}/"}}'
    )


def crosslinks_html(current_kind, current_slug):
    service_links = "".join(
        f'<li><a href="/services/{slug}/">{data["nav"]}</a></li>'
        for slug, data in SERVICES.items() if not (current_kind == "service" and slug == current_slug)
    )
    location_links = "".join(
        f'<li><a href="/locations/{slug}/">{data["name"]}</a></li>'
        for slug, data in LOCATIONS.items() if not (current_kind == "location" and slug == current_slug)
    )
    return f"""        <h2>Explore our services</h2>
        <ul class="crosslink-pills">{service_links}</ul>
        <h2 style="margin-top:28px">Towns we serve</h2>
        <ul class="crosslink-pills">{location_links}</ul>"""


def main():
    pages = []

    for slug, data in SERVICES.items():
        path = os.path.join(ROOT, "services", slug, "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(page_html(
                title=data["title"], meta=data["meta"], h1=data["h1"], sub=data["sub"],
                body=data["body"].strip(),
                canonical=f"{BASE_URL}/services/{slug}/",
                breadcrumb_label=data["nav"],
                aside_kind="service",
                jsonld=service_jsonld(slug, data),
                crosslinks=crosslinks_html("service", slug),
            ))
        pages.append(f"/services/{slug}/")

    for slug, data in LOCATIONS.items():
        path = os.path.join(ROOT, "locations", slug, "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(page_html(
                title=data["title"], meta=data["meta"], h1=data["h1"], sub=data["sub"],
                body=data["blurb"].strip(),
                canonical=f"{BASE_URL}/locations/{slug}/",
                breadcrumb_label=f"Movers in {data['name']}, VA",
                aside_kind="location",
                jsonld=location_jsonld(slug, data),
                crosslinks=crosslinks_html("location", slug),
            ))
        pages.append(f"/locations/{slug}/")

    today = datetime.date.today().isoformat()
    urls = "\n".join(
        f"  <url><loc>{BASE_URL}{p}</loc><lastmod>{today}</lastmod></url>"
        for p in ["/"] + pages
    )
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')

    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")

    print(f"Generated {len(pages)} pages + sitemap.xml + robots.txt")


if __name__ == "__main__":
    main()
