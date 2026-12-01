# design.md: iamknr.in services, trainer and city pages

Written before the build. Sources: Envato Elements digital marketing web templates (reviewed 1 Dec 2026), the existing site look, and what ranks for these queries. Nothing is copied from a template. We take patterns only.

## 1. What the references show
- Envato's digital marketing set is split in two. Dark agency kits (black, neon green or purple, big type, dense cards) and light kits (white, soft gradients, illustrations). Both look like templates. Both bury proof.
- Pages that convert for consultants lead with a person, one number and one button. Stock illustrations do not.
- Our edge: real proof (numbers, case studies, LinkedIn recommendations) and a real face. Design must make those the loudest thing on the page.

## 2. Base look (matches iamknr.in so the site feels like one place)
- Paper #ebe7df, ink #151210, red #d81e16 as the single accent. No black backgrounds except the sticky stack cards and the footer band.
- Type: Archivo (headings, 800), Instrument Serif italic for one emphasised word per heading, JetBrains Mono for labels and numbers.
- Headings are large, tight (line-height 0.98), left aligned. Body 17px, line-height 1.6, max width 66ch.
- Round portrait (supplied image, red tint) in the hero, 160px mobile, 260px desktop, with a thin ink ring. alt text names the person.

## 3. Regional accents (one accent swap per region, layout stays identical)
Colour is a small cue, not a new design. Set with a CSS variable on `<body data-region>`.
- India (default): red #d81e16, warm paper. Saffron #e8861a used only on the city chip.
- UK: deep navy #14284b accent, same paper. Calm, understated, more copy, fewer exclamation marks.
- US: royal blue #1f4fd8, whiter paper #f4f2ee, shorter copy, outcome numbers first.
- UAE: teal #0e7c72 with a gold #b98a2e hairline, wider spacing, premium tone.
Contrast rule: every accent on paper must pass 4.5:1 for text. Checked before ship.

## 4. Page anatomy (service and city pages)
1. Sticky slim header (logo, Services, Training, Book a call button).
2. Hero: eyebrow (service + place), H1 with the target keyword, one-line answer, two buttons (Book a call, See proof), portrait, three proof chips.
3. Answer block (40 to 60 words, speakable, for AI search).
4. Stacking cards section (see 5): "How it works" or "What you get", 3 to 5 cards.
5. Proof strip: real numbers with the limit written beside each.
6. Case study cards linking to blog posts.
7. Testimonials (training and trainer pages only): exact LinkedIn quotes, name, link to the recommendations section.
8. City or region block (city pages): what is local, what is not. Says plainly the work is done remotely from India.
9. FAQ (details/summary, matches FAQPage schema word for word).
10. Related services and cities, internal links.
11. Final call to action band, ink background.

## 5. Motion
- Sticky stacking cards: container with N cards, each `position: sticky; top: calc(88px + i*18px)`, equal height, each card slightly scales the previous (scale 0.96 via IntersectionObserver). Card 1 sticks, the next slides over it, until the last, then the page scrolls on. Mobile keeps the stack with smaller offset (top 72px + i*10px).
- Scroll reveals: `.rv` fades and rises 16px. Classes are added by JS only, so content is visible without JS.
- Counters on proof numbers count up once.
- Buttons: red fill, ink arrow slides 4px right, background wipes from left on hover (transform only), focus ring 3px.
- Nav underline draws on hover.
- All motion off under `prefers-reduced-motion`. Only transform and opacity animate.

## 6. Conversion rules
- One primary action per screen: Book a call (topmate.io/iamknr). Secondary: See proof.
- Button appears in header, hero, after proof, after FAQ, in the closing band.
- Training pages: Ads Mentor, AIM, one on one session, corporate session, book (books.iamknr.in).
- No fake urgency. Real dates only (Ads Mentor batch 10 Dec 2026).

## 7. SEO and content rules
- One H1 per page containing the target phrase. Title under 60 characters, description under 155.
- Self canonical on every page that has unique content. City pages that cannot carry unique content do not get built.
- Every city page needs at least 5 unique elements: local market context, a service angle for that city's industries, one relevant FAQ, a nearby cities list, and a named local use case. Minimum about 500 unique words.
- Schema: Service with areaServed, BreadcrumbList, FAQPage, Person. Testimonials are plain HTML, no Review or AggregateRating markup.
- Internal links: hub to services to cities and back, trainer page to training page, breadcrumb on every page.
- Images: webp where possible, width and height set, portrait loaded eager, rest lazy.

## 8. Performance and accessibility
- No framework. One CSS file, one small JS file (under 4 KB), fonts preloaded, `font-display: swap`.
- Target Lighthouse mobile 95 or more, CLS under 0.05.
- Keyboard focus visible, skip link, headings in order, tap targets 44px, alt text on all images.

## 9. Honesty rules for claims
- Quote testimonials exactly as written on LinkedIn, trimmed with ellipses only, with the link to the recommendations section.
- Case study numbers come from the published case studies. Limits are stated next to them.
- No "best in India" claim as a statement of fact. The trainer page is titled around the search and explains how to choose.
