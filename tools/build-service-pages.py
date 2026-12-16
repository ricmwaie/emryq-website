#!/usr/bin/env python3
"""Builds one page per main service (e.g. /web-design-nairobi/index.html).

The pages are plain static HTML, so the server needs nothing new. To change a
service page, edit its entry in SERVICES below and run:

    python3 tools/build-service-pages.py

from the repository root, then commit the regenerated folders.
"""
import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://emryq.co.ke"
VERSION = "20261216"  # keep in step with the ?v= on styles.css and main.js in index.html

WA_ICON = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3Z"/></svg>')
FB_ICON = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.4 0-4.1 1.5-4.1 4.2v2.3H7.5V14h2.7v8h3.3Z"/></svg>'
LI_ICON = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M6.9 8.8H3.6V20h3.3V8.8ZM5.3 3.6a1.9 1.9 0 1 0 0 3.9 1.9 1.9 0 0 0 0-3.9ZM20.4 13.6c0-3-1.6-5-4.4-5-1.4 0-2.4.8-2.8 1.5V8.8H10V20h3.3v-5.6c0-1.5.3-2.9 2.1-2.9 1.8 0 1.8 1.7 1.8 3V20h3.3v-6.4Z"/></svg>'

CLIENTS = [
    ("london-distillers", "London Distillers (East Africa) Ltd", 162, 174),
    ("color-labels-kenya", "Color Labels Kenya", 200, 200),
    ("kenya-ent-society", "Kenya ENT Society", 197, 200),
    ("the-chocolate-bar", "The Chocolate Bar", 440, 58),
    ("steel-structures", "Steel Structures Ltd", 306, 184),
    ("betnare", "Betnare", 194, 72),
    ("civolab", "CIVO Laboratory", 231, 180),
]

CASES = [
    ("kents", "Kenya ENT Society", "kenyaentsociety.or.ke", "Medical association",
     "Membership applications, a member portal, CPD events and the society's journal in one place."),
    ("eaacd", "EAACD", "eaacdafrica.org", "Regional association",
     "A warm, photo-led site sharing resources and events across ten Eastern African countries."),
    ("civolab", "CIVO Laboratory", "civolab.co.ke", "Engineering lab",
     "Clear service pages for engineers and contractors, with a contact form and WhatsApp on every page."),
]

# ---------------------------------------------------------------------------
# Service content. "pick" must match an option in the home page quote form.
# ---------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "web-design-nairobi",
        "cta": "your website",
        "short": "Website design",
        "group": "web",
        "pick": "Get Found Starter",
        "title": "Website Design in Nairobi | Emryq Enterprises",
        "description": "Mobile-first business websites in Nairobi with WhatsApp chat, M-Pesa checkout and Google Business Profile setup. Free scoping call and a written quote in 24 hours.",
        "eyebrow": "Website design · Nairobi",
        "h1": "Websites that bring you calls and WhatsApp chats.",
        "lede": "Fast, mobile-first sites built for how your customers really search and buy: on their phones, on mobile data, one tap from WhatsApp or M-Pesa.",
        "wa": "Hi Emryq, I'd like to talk about a website for my business.",
        "facts": [("1–2 wks", "for a Starter site once we have your content"), ("M-Pesa", "and card checkout for online shops"), ("Yours", "domain and site registered in your name")],
        "mock": "browser",
        "included_title": "Everything a business site needs",
        "included": [
            ("Mobile-first design", "Laid out for phones first, because that's where most of your visitors are."),
            ("WhatsApp and click-to-call", "Buttons on every page, so a visitor becomes a conversation in one tap."),
            ("Ready for Google", "On-page SEO, Google Maps and your Business Profile set up properly."),
            ("Fast on mobile data", "Light pages and compressed photos that load quickly on any network."),
            ("M-Pesa and card checkout", "For online shops: take payments the way Kenyan customers prefer."),
            ("Easy to keep current", "We train your team, or keep it updated for you on a Care Plan."),
        ],
        "packages": [
            ("Get Found Starter", ["3 to 5 mobile-first pages", "WhatsApp button and contact form", "Google Business Profile setup", "Basic on-page SEO"], "Get Found Starter"),
            ("Business Growth Site", ["Up to 10 pages, or an online shop", "M-Pesa or card checkout", "Blog and Google Analytics", "Training for your team"], "Business Growth Site"),
            ("Care Plan", ["Hosting and daily backups", "Security and software updates", "Small text and photo edits", "Help when you need it"], "Care Plan for an existing site"),
        ],
        "fit_title": "Built for businesses like yours",
        "fit": ["Clinics & pharmacies", "Schools", "Restaurants & cafés", "Manufacturers", "Associations & NGOs", "Law & accounting firms", "Real estate", "Hotels & Airbnbs", "Shops & retail"],
        "proof": "cases",
        "steps": [("Scoping call", "A free 20-minute call about your goals."), ("Written quote", "One fixed price and timeline within 24 hours."), ("Design & build", "You review every page before launch."), ("Launch & care", "We go live and keep it running.")],
        "faqs": [
            ("How long does a website take?", "A Starter site usually takes 1 to 2 weeks once we have your text and photos. A Growth site or online shop takes 3 to 6 weeks, depending on the number of pages and products."),
            ("How much does a website cost?", "It depends on the number of pages, whether you sell online, and how much content we write for you. After a short scoping call we send a written quote with one fixed figure."),
            ("Can you redesign my current website?", "Yes. We start with a free audit of your current site and Google listing, then suggest what to keep, fix or rebuild."),
            ("Do I own the website and domain?", "Yes. The domain is registered in your name and the site is yours. Domain and hosting are billed at cost, with no mark-up."),
            ("Can customers pay with M-Pesa?", "Yes. Online shops on the Business Growth Site package can take M-Pesa and card payments at checkout."),
        ],
    },
    {
        "slug": "branding-graphic-design",
        "cta": "your brand",
        "short": "Branding & design",
        "group": "design",
        "pick": "Brand identity",
        "title": "Logo Design, Branding & Graphic Design in Nairobi | Emryq",
        "description": "Logo design, brand identity, social media graphics, flyers, company profiles, labels and packaging for businesses in Nairobi and beyond.",
        "eyebrow": "Branding & graphic design",
        "h1": "A brand people remember, used the same way everywhere.",
        "lede": "A logo, colours and fonts that fit your business, and the social posts, flyers, profiles and labels that carry them.",
        "wa": "Hi Emryq, I'd like to talk about branding or design for my business.",
        "facts": [("Options", "logo concepts to choose from"), ("Print + web", "files ready for both"), ("Monthly", "design packages available")],
        "mock": "brand",
        "included_title": "From logo to every piece people see",
        "included": [
            ("Logo design", "Distinct concepts to choose from, refined until it feels right."),
            ("Colours and fonts", "A palette and type that make everything look like you."),
            ("Stationery", "Business cards, letterheads and email signatures."),
            ("Brand guide", "A simple guide so staff and printers use the brand consistently."),
            ("Social and ad graphics", "Posts, stories and ad creatives that stop the scroll."),
            ("Print, labels and packaging", "Flyers, banners, company profiles, product labels and boxes."),
        ],
        "packages": [
            ("Brand Identity", ["Logo design, with options", "Colour palette and fonts", "Business cards and letterheads", "Simple brand guide"], "Brand identity"),
            ("Graphic Design", ["Social media and ad graphics", "Flyers, posters and banners", "Company profiles and brochures", "Labels and packaging"], "Graphic design"),
        ],
        "fit_title": "Good for",
        "fit": ["New businesses", "Rebrands", "Product launches", "Company profiles", "Event branding", "Food & drink labels", "Social media pages"],
        "proof": "logos",
        "steps": [("Brief", "We learn your business, customers and taste."), ("Concepts", "You get options to choose from."), ("Refine", "We polish the one you pick."), ("Hand over", "Every file, ready for print and web.")],
        "faqs": [
            ("How many logo options do I get?", "You get a few distinct concepts to choose from. We then refine the one you pick through the revision rounds in your quote."),
            ("Do I own the final files?", "Yes. Once the project is paid, the logo and all final files are yours, including versions for print, web and social media."),
            ("Can you design for an existing brand?", "Yes. If you already have a logo, we design social posts, flyers, profiles and packaging that follow it."),
            ("Do you offer monthly design support?", "Yes. A monthly design package covers a set number of social posts and other pieces each month."),
        ],
    },
    {
        "slug": "ppc-advertising",
        "cta": "your ads",
        "short": "PPC ads",
        "group": "marketing",
        "pick": "PPC ads (Google, Meta, X)",
        "title": "Google Ads, Facebook & Instagram Ads Management in Kenya | Emryq",
        "description": "Pay-per-click campaigns on Google, Facebook, Instagram and X, managed from Nairobi. Conversion tracking for calls and WhatsApp chats, and a monthly report in plain language.",
        "eyebrow": "PPC advertising · Our specialty",
        "h1": "Ads on Google, Meta and X that bring enquiries, not just clicks.",
        "lede": "We plan, set up and manage your campaigns, track every call, form and WhatsApp chat they bring, and report in plain language each month.",
        "wa": "Hi Emryq, I'd like to talk about running ads for my business.",
        "facts": [("Direct", "you pay Google, Meta or X for ad spend"), ("Tracked", "calls, chats and forms from every ad"), ("Monthly", "results report in plain language")],
        "mock": "ads",
        "included_title": "Every channel, one team",
        "included": [
            ("Google Search and Maps", "Show up when people search for what you sell, near where they are."),
            ("YouTube", "Video ads aimed at the audiences most likely to buy."),
            ("Facebook and Instagram", "Ads aimed by location, interests and age, with WhatsApp buttons."),
            ("X (Twitter) ads", "Reach conversations as they happen, ideal for launches and events."),
            ("Conversion tracking", "We measure the calls, chats and forms each ad brings, not just clicks."),
            ("Monthly optimisation", "We cut what doesn't work, grow what does, and explain it all."),
        ],
        "packages": None,
        "fit_title": "Great for",
        "fit": ["Getting more calls", "Filling bookings", "Selling online", "Launching products", "Recruiting members", "Promoting events", "Local shops & clinics"],
        "proof": "logos",
        "steps": [("Goals and budget", "A free call about what a lead is worth to you."), ("Setup and tracking", "Accounts, ads and conversion tracking."), ("Launch and optimise", "We watch closely and improve weekly."), ("Monthly report", "What you spent, what it brought, what's next.")],
        "faqs": [
            ("Who pays for the ads?", "You pay Google, Meta or X directly for ad spend, so you always see exactly where your money goes. Our fee covers planning, setup, management and reporting."),
            ("Is there a minimum ad budget?", "There's no fixed minimum. On the scoping call we suggest a starting budget that fits your goals and your market."),
            ("How soon will I see results?", "Search ads can bring enquiries within days of going live. We usually give a campaign a few weeks to learn and settle before judging it."),
            ("Do I need a website to run ads?", "It helps, but it isn't required. Ads can send people straight to WhatsApp, a call or your Google Business Profile, and we'll tell you which fits best."),
        ],
    },
    {
        "slug": "bulk-sms-kenya",
        "cta": "your next SMS campaign",
        "short": "Bulk SMS",
        "group": "marketing",
        "pick": "Bulk SMS",
        "title": "Bulk SMS in Kenya with a Branded Sender ID | Emryq",
        "description": "Branded bulk SMS for Kenyan businesses: sender ID setup, customer lists, personalised and scheduled messages, and delivery reports for every campaign.",
        "eyebrow": "Bulk SMS · Kenya",
        "h1": "Reach every customer's phone with one branded SMS.",
        "lede": "Promotions, reminders and announcements sent under your business name to the right customer groups, with a delivery report for every send.",
        "wa": "Hi Emryq, I'd like to talk about bulk SMS for my business.",
        "facts": [("Branded", "your business name as the sender"), ("Scheduled", "to land when customers read"), ("Reports", "delivery results for every send")],
        "mock": "sms",
        "included_title": "Everything you need to text customers",
        "included": [
            ("Branded sender ID", "Messages arrive from your business name. We handle the application."),
            ("Lists and groups", "Upload your contacts and group them by branch, product or status."),
            ("Personalised messages", "Greet each customer by name and include their own details."),
            ("Scheduling", "Write today, send at the best time: before payday, the weekend or an event."),
            ("Delivery reports", "See what was delivered for every campaign."),
            ("Opt-outs handled", "An easy way to unsubscribe, as Kenya's data protection law expects."),
        ],
        "packages": None,
        "fit_title": "Popular uses",
        "fit": ["Promotions & offers", "Appointment reminders", "Payment reminders", "Event invitations", "Member notices", "School updates", "Order updates"],
        "proof": "logos",
        "steps": [("Sender ID", "We set up your business name as the sender."), ("Contacts", "Upload and group your customer list."), ("Schedule", "We help word it and pick the time."), ("Send and report", "Delivery report after every campaign.")],
        "faqs": [
            ("What is a sender ID?", "It's the name customers see instead of a phone number, for example YOURBRAND. We handle the application with the mobile networks for you."),
            ("How long does setup take?", "Safaricom usually approves a new sender ID within a few working days. Airtel and Telkom can take 7 to 14 working days. We start the application as soon as you confirm."),
            ("Can I use my own customer list?", "Yes, as long as your contacts agreed to hear from you. Every campaign includes a simple way to opt out."),
            ("How is Bulk SMS priced?", "By the number of messages you send, plus a one-time fee to register your sender ID with the networks. Tell us roughly how many customers you have and how often you'll send, and we'll quote."),
        ],
    },
    {
        "slug": "x-trending-kenya",
        "cta": "your trending day",
        "short": "X Trending",
        "group": "marketing",
        "pick": "X Trending",
        "title": "Get Trending on X in Kenya | Hashtag Campaigns | Emryq",
        "description": "Get your brand or hashtag trending on X (Twitter) in Kenya on the day you choose. Hashtag planning, a coordinated posting team and a results report.",
        "eyebrow": "X (Twitter) trending",
        "h1": "Get your brand trending on X on the day it matters.",
        "lede": "For launches, events and promotions: we plan the hashtag and messages, and a coordinated team posts on the day so the conversation takes off.",
        "wa": "Hi Emryq, I'd like to get my brand trending on X.",
        "facts": [("Your day", "you choose the date"), ("Planned", "hashtag, posts and graphics"), ("Reported", "results after the campaign")],
        "mock": "trend",
        "included_title": "A trend, planned from start to finish",
        "included": [
            ("Hashtag planning", "A short, memorable hashtag that's free to own on the day."),
            ("Message plan", "Posts, angles and graphics written around your launch or event."),
            ("Coordinated team", "A team that posts and engages together, at the right times."),
            ("Live on the day", "We watch the conversation and keep momentum going."),
            ("Pairs with ads and influencers", "Add X ads or influencers for even more reach."),
            ("Results report", "Reach, mentions and screenshots of how the hashtag performed."),
        ],
        "packages": None,
        "fit_title": "Great for",
        "fit": ["Product launches", "Events & conferences", "Promotions", "Brand anniversaries", "Big announcements", "Hashtag challenges"],
        "proof": "logos",
        "steps": [("Brief and date", "Tell us the goal and the day."), ("Plan", "Hashtag, posts and graphics for your approval."), ("Campaign day", "The team posts and engages live."), ("Report", "How far it went, with screenshots.")],
        "faqs": [
            ("How far ahead should I book?", "As early as you can, ideally a week or more before your date, so there's time to plan the hashtag and content."),
            ("Is trending guaranteed?", "Trends depend on what else is happening that day. We plan the timing and volume to give your hashtag the best chance, and report exactly how it performed."),
            ("Can it run alongside ads or influencers?", "Yes. Combining a trend with X ads or influencer posts gives your launch more reach."),
        ],
    },
    {
        "slug": "influencer-marketing-kenya",
        "cta": "your influencer campaign",
        "short": "Influencer marketing",
        "group": "marketing",
        "pick": "Influencer marketing",
        "title": "Influencer Marketing in Kenya | Emryq",
        "description": "Influencer marketing for Kenyan brands: influencers matched to your audience, campaign briefs, coordination and a results report.",
        "eyebrow": "Influencer marketing",
        "h1": "The right influencers for your brand, not just the biggest.",
        "lede": "We match you with creators whose followers are your customers, shape the campaign around your goals, and coordinate every post.",
        "wa": "Hi Emryq, I'd like to talk about an influencer campaign.",
        "facts": [("Matched", "to your audience, not follower count"), ("Handled", "briefs, timing and approvals"), ("Reported", "results after the campaign")],
        "mock": "creators",
        "included_title": "Influencer campaigns, handled for you",
        "included": [
            ("Influencer matching", "Creators chosen for audience fit: location, interests and engagement."),
            ("Campaign ideas and briefs", "Clear briefs shaped around what you want people to do."),
            ("Introductions and coordination", "We handle the back-and-forth with each influencer."),
            ("Your approval", "You see the plan and posts before they go live."),
            ("Timed with your plans", "Posts land with your launches, events and promotions."),
            ("Results report", "Reach, engagement and what the campaign brought in."),
        ],
        "packages": None,
        "fit_title": "Platforms we work on",
        "fit": ["Instagram", "TikTok", "X", "Facebook", "YouTube"],
        "proof": "logos",
        "steps": [("Brief", "Your goal, audience and budget."), ("Shortlist", "Matched influencers for you to approve."), ("Campaign", "Briefs, posts and timing coordinated."), ("Report", "What it reached and what it brought.")],
        "faqs": [
            ("How do you choose influencers?", "By audience fit first: where their followers are, their interests and how engaged they are. A smaller creator with the right audience often beats a big name."),
            ("Who pays the influencers?", "Influencer fees are shown separately in your quote, and nothing is booked until you approve the shortlist and the costs."),
            ("Do I approve the posts?", "Yes. You see the plan and the content before anything goes live."),
        ],
    },
]

ICONS = {
    "web": "M3 5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-6v2h3v2H8v-2h3v-2H5a2 2 0 0 1-2-2V5Zm2 0v10h14V5H5Z",
    "design": "M12 3a9 9 0 0 0 0 18c1 0 1.5-.7 1.5-1.5 0-.4-.2-.8-.4-1.1-.3-.3-.4-.6-.4-1 0-.8.7-1.5 1.5-1.5H16a5 5 0 0 0 5-5c0-4.4-4-8-9-8Zm-5.5 9a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm3-4a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm5 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Zm3 4a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3Z",
    "marketing": "M3 10v4a1 1 0 0 0 1 1h2l4 4V5L6 9H4a1 1 0 0 0-1 1Zm13.5 2A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4ZM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6Z",
}


def e(s):
    return html.escape(s, quote=True)


def quote_url(pick):
    return "/?service=" + quote(pick) + "#quote"


def mockup(kind):
    if kind == "browser":
        return ('<div class="mock mock-browser" aria-hidden="true"><span class="case-bar"><i></i><i></i><i></i><b>yourbusiness.co.ke</b></span>'
                '<img src="/assets/work/kents.jpg" width="1200" height="716" alt="" fetchpriority="high">'
                '<span class="mock-chip mock-chip-wa">WhatsApp us</span><span class="mock-chip mock-chip-pay">Pay with M-Pesa</span></div>')
    if kind == "brand":
        return ('<div class="mock mock-brand" aria-hidden="true"><div class="brand-logo"><span class="brand-swirl"></span><b>yourbrand</b></div>'
                '<div class="brand-swatches"><i style="--s:var(--c-coral)"></i><i style="--s:var(--night)"></i><i style="--s:var(--c-sun)"></i><i style="--s:var(--tint)"></i></div>'
                '<div class="brand-type"><span>Aa</span><small>Headings<br>Body text</small></div>'
                '<div class="brand-card"><b>Jane Wanjiru</b><small>Director · yourbrand</small></div></div>')
    if kind == "ads":
        return ('<div class="mock mock-ads" aria-hidden="true">'
                '<div class="ad-search"><span class="ad-query">dentist near me</span><p class="ad-spons">Sponsored · yourclinic.co.ke</p>'
                '<p class="ad-title">Family Dentist in Kilimani | Book Today</p><p class="ad-text">Open Saturdays. Call or WhatsApp for same-week appointments.</p>'
                '<span class="ad-btns"><i>Call</i><i>Directions</i></span></div>'
                '<div class="ad-social"><p class="ad-spons">Sponsored</p><div class="ad-img"><span class="brand-swirl"></span></div>'
                '<p class="ad-row"><b>Weekend offer: 20% off</b><i>Send WhatsApp message</i></p></div>'
                '<div class="ad-stat"><b>+38</b><small>WhatsApp chats<br>this week</small></div></div>')
    if kind == "sms":
        return ('<div class="mock mock-phone" aria-hidden="true"><div class="phone-top"><span class="phone-avatar">Y</span><b>YOURBRAND</b></div>'
                '<div class="sms">Hi Achieng, your appointment is tomorrow at 10am. Reply 1 to confirm. STOP to opt out.</div>'
                '<div class="sms">Payday offer! 15% off all orders this weekend only. Show this SMS in store.</div>'
                '<div class="sms sms-last">Thank you for shopping with us, Brian. Your order is on its way.</div>'
                '<div class="phone-report"><span>Delivered</span><b>4,812 / 4,900</b></div></div>')
    if kind == "trend":
        return ('<div class="mock mock-trend" aria-hidden="true"><p class="trend-head">Trending in Kenya</p>'
                '<ol><li><small>1 · Trending</small><b>#YourLaunchDay</b><small>18.4K posts</small></li>'
                '<li><small>2 · Sports</small><b>#MatchDay</b><small>12.1K posts</small></li>'
                '<li><small>3 · Trending</small><b>Nairobi</b><small>9,870 posts</small></li>'
                '<li><small>4 · Entertainment</small><b>#FridayVibes</b><small>6,402 posts</small></li></ol></div>')
    if kind == "creators":
        cards = [("A", "Amani", "Lifestyle · Nairobi", "92%"), ("W", "Wambui", "Food · Mombasa", "88%"), ("K", "Kip", "Tech · Eldoret", "85%")]
        out = '<div class="mock mock-creators" aria-hidden="true">'
        for i, (a, n, niche, fit) in enumerate(cards):
            out += (f'<div class="creator" style="--i:{i}"><span class="creator-av">{a}</span><div><b>{n}</b><small>{niche}</small></div>'
                    f'<span class="creator-fit">{fit}<small>audience fit</small></span></div>')
        return out + "</div>"
    return ""


def header(s):
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="Emryq Enterprises, home"><span class="logo" role="img" aria-label="Emryq"></span></a>
    <nav class="nav" aria-label="Main">
      <a href="/#services">Services</a>
      <a href="/#clients">Clients</a>
      <a href="/#work">Our work</a>
      <a href="#faq">FAQ</a>
      <a href="{e(quote_url(s["pick"]))}" class="nav-cta">Free consultation</a>
    </nav>
  </div>
</header>'''


def footer(current=None):
    links = "".join(
        f'<li><a href="/{x["slug"]}/"{" aria-current=\"page\"" if x["slug"] == current else ""}>{e(x["short"])}</a></li>' for x in SERVICES
    )
    return f'''<footer class="site-footer">
  <div class="wrap footer-inner">
    <a class="brand" href="/" aria-label="Emryq Enterprises, home"><span class="logo logo-sm" role="img" aria-label="Emryq"></span></a>
    <p>Emryq Enterprises · Websites, branding and digital marketing · Nairobi, serving clients worldwide<br><span class="footer-contact"><a data-wa-link href="https://wa.me/254723394134" target="_blank" rel="noopener">WhatsApp <span data-wa-display>+254 723 394 134</span></a> · <a data-email-link href="mailto:mwaieric@gmail.com"><span data-email-display>mwaieric@gmail.com</span></a></span></p>
    <ul class="social">
      <li><a href="https://www.facebook.com/emryqE/" target="_blank" rel="noopener" aria-label="Emryq on Facebook">{FB_ICON}<span>Facebook</span></a></li>
      <li><a data-linkedin href="#" target="_blank" rel="noopener" aria-label="Emryq on LinkedIn" hidden>{LI_ICON}<span>LinkedIn</span></a></li>
    </ul>
    <nav class="footer-services" aria-label="Services"><ul>{links}</ul></nav>
    <p class="copy">© <span data-year>2026</span> Emryq Enterprises</p>
  </div>
</footer>'''


def jsonld(s):
    url = f"{SITE}/{s['slug']}/"
    graph = [
        {
            "@type": "Service",
            "@id": url + "#service",
            "name": s["short"],
            "serviceType": s["short"],
            "description": s["description"],
            "url": url,
            "provider": {"@id": SITE + "/#business"},
            "areaServed": [{"@type": "Country", "name": "Kenya"}, "Worldwide"],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/#services"},
                {"@type": "ListItem", "position": 3, "name": s["short"], "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)


def page(s):
    url = f"{SITE}/{s['slug']}/"
    g = s["group"]
    facts = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in s["facts"])
    included = "".join(
        f'<li class="reveal"><span class="inc-icon" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22"><path fill="currentColor" d="{ICONS[g]}"/></svg></span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
        for t, d in s["included"]
    )
    packages = ""
    if s["packages"]:
        cards = ""
        for name, items, pick in s["packages"]:
            lis = "".join(f"<li>{e(i)}</li>" for i in items)
            cards += (f'<article data-group="{g}" class="package"><p class="tag">{e(s["short"])}</p><h3>{e(name)}</h3>'
                      f'<p class="range">Pricing on enquiry</p><ul>{lis}</ul>'
                      f'<a class="pkg-link" href="{e(quote_url(pick))}">Enquire</a></article>')
        packages = f'''
  <section class="svc-packages" aria-labelledby="pk-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Packages</p><h2 id="pk-h" class="section-title">Pick a starting point</h2><p>Every project is priced to fit. Enquire about any package for a free scoping call and a written quote within 24 hours.</p></div>
      <div class="svc-pkg-grid svc-pkg-{len(s["packages"])}">{cards}</div>
    </div>
  </section>'''
    fit = "".join(f"<li>{e(x)}</li>" for x in s["fit"])
    if s["proof"] == "cases":
        cards = "".join(
            f'<a class="svc-case" href="https://{d}" target="_blank" rel="noopener"><span class="case-bar" aria-hidden="true"><i></i><i></i><i></i><b>{d}</b></span>'
            f'<img src="/assets/work/{k}.jpg" width="1200" height="716" alt="Home page of the {e(n)} website" loading="lazy">'
            f'<span class="svc-case-body"><small>{e(t)}</small><b>{e(n)}</b><span>{e(x)}</span></span></a>'
            for k, n, d, t, x in CASES
        )
        proof = f'''<div class="section-head"><p class="eyebrow">Our work</p><h2 id="pr-h" class="section-title">Sites we've built</h2><p>A few of the websites Emryq has designed and built. <a href="/#work">See the full case studies</a>.</p></div>
      <div class="svc-cases">{cards}</div>'''
    else:
        tiles = "".join(
            f'<li class="logo-tile"><img src="/assets/clients/{f}.webp" alt="{e(n)} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></li>'
            for f, n, w, h in CLIENTS
        )
        proof = f'''<div class="section-head"><p class="eyebrow">Trusted by</p><h2 id="pr-h" class="section-title">Businesses we've worked with</h2><p>Manufacturers, associations, hospitality and betting brands in Kenya.</p></div>
      <ul class="logo-wall">{tiles}<li class="logo-tile logo-tile-cta"><a href="{e(quote_url(s["pick"]))}"><span class="logo-name">Your business next?</span><span class="logo-sector">Get a free quote →</span></a></li></ul>'''
    steps = "".join(f'<li class="reveal"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in s["steps"])
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in s["faqs"])
    others = "".join(
        f'<li><a href="/{x["slug"]}/" data-group="{x["group"]}">{e(x["short"])} <span aria-hidden="true">→</span></a></li>'
        for x in SERVICES if x["slug"] != s["slug"]
    )
    qurl = e(quote_url(s["pick"]))
    return f'''<!doctype html>
<html lang="en-KE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(s["title"])}</title>
<meta name="description" content="{e(s["description"])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="geo.region" content="KE-30">
<meta name="geo.placename" content="Nairobi">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Emryq Enterprises">
<meta property="og:locale" content="en_KE">
<meta property="og:title" content="{e(s["title"])}">
<meta property="og:description" content="{e(s["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(s["title"])}">
<meta name="twitter:description" content="{e(s["description"])}">
<meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
<meta name="theme-color" content="#0b2c3d">
<script type="application/ld+json">
{jsonld(s)}
</script>
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="/styles.css?v={VERSION}">
</head>
<body class="svc-page" data-group="{g}">
<!-- Built by tools/build-service-pages.py: edit the content there, not here. -->
{header(s)}

<main id="top">
  <section class="hero svc-hero">
    <div class="wrap hero-inner">
      <div class="hero-copy">
        <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/#services">Services</a></li><li aria-current="page">{e(s["short"])}</li></ol></nav>
        <p class="eyebrow">{e(s["eyebrow"])}</p>
        <h1>{e(s["h1"])}</h1>
        <p class="lede">{e(s["lede"])}</p>
        <div class="hero-actions">
          <a class="btn btn-wa" data-wa-link data-wa-text="{e(s["wa"])}" href="{qurl}" target="_blank" rel="noopener">{WA_ICON} Chat on WhatsApp</a>
          <a class="btn btn-ghost" href="{qurl}">Request a quote</a>
        </div>
        <dl class="hero-stats">{facts}</dl>
      </div>
      <div class="hero-mark svc-mark">
        <span class="swirl" aria-hidden="true"></span>
        {mockup(s["mock"])}
      </div>
    </div>
  </section>

  <section class="svc-included" aria-labelledby="inc-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">What's included</p><h2 id="inc-h" class="section-title">{e(s["included_title"])}</h2></div>
      <ul class="inc-grid">{included}</ul>
      <div class="svc-fit"><p class="group-label">{e(s["fit_title"])}</p><ul class="pills">{fit}</ul></div>
    </div>
  </section>
{packages}
  <section class="process" aria-labelledby="process-h">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">How it works</p><h2 id="process-h" class="section-title">Simple from first call to results</h2></div>
      <ol class="steps steps-4">{steps}</ol>
    </div>
  </section>

  <section class="svc-proof" aria-labelledby="pr-h">
    <div class="wrap">
      {proof}
    </div>
  </section>

  <section id="faq" class="faq svc-faq" aria-labelledby="faq-h">
    <div class="wrap faq-inner">
      <div class="faq-aside">
        <p class="eyebrow">FAQ</p>
        <h2 id="faq-h" class="section-title">Common questions</h2>
        <div class="faq-help">
          <p class="faq-help-title">Still have a question?</p>
          <p>Ask us on WhatsApp and we'll usually reply the same day.</p>
          <a class="btn btn-wa" data-wa-link data-wa-text="{e(s["wa"])}" href="{qurl}" target="_blank" rel="noopener">Chat on WhatsApp</a>
        </div>
      </div>
      <div class="faq-list">{faqs}</div>
    </div>
  </section>

  <section class="svc-cta" aria-labelledby="cta-h">
    <div class="wrap svc-cta-inner">
      <div>
        <h2 id="cta-h">Let's talk about {e(s["cta"])}.</h2>
        <p>Free 20-minute scoping call, then a one-page written quote within 24 hours.</p>
      </div>
      <div class="hero-actions">
        <a class="btn btn-light" href="{qurl}">Get a free quote</a>
        <a class="btn btn-wa" data-wa-link data-wa-text="{e(s["wa"])}" href="{qurl}" target="_blank" rel="noopener">{WA_ICON} WhatsApp</a>
      </div>
    </div>
    <nav class="wrap svc-others" aria-label="Other services"><p class="group-label">Other services</p><ul>{others}</ul></nav>
  </section>
</main>

{footer(s["slug"])}

<a class="wa-float" data-wa-link data-wa-text="{e(s["wa"])}" href="{qurl}" target="_blank" rel="noopener" aria-label="Chat with Emryq on WhatsApp">
  {WA_ICON.replace('width="18" height="18"', 'width="26" height="26"')}
</a>
<script src="/main.js?v={VERSION}"></script>
</body>
</html>
'''


def main():
    for s in SERVICES:
        out = ROOT / s["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(s), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
