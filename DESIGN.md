# Дожить до Нового года

## Direction
A pocket Christmas calendar for tired Russian-speaking adults. Reference: a mid-century printed Christmas postcard, restrained botanical illustration and embossed paper doors. Hybrid: expressive introductory page and a simple calendar/card utility. No gamification or completion pressure.

## Tokens and runtime ownership
`style.css :root` owns runtime tokens: green #244638, wine #9D3935, cream #F5E7D2, gold #D4B477. Export uses the same four specified brand colors. Update both together. Noto Serif Display (Festive) for titles, Noto Sans (Body) for supporting text; bundled subsets support Cyrillic. Body baseline 16px. Small secondary captions are deliberately restrained; essential card copy is 22–24px.

## Layout
Desktop: asymmetrical title and tilted postcard, then seven calendar columns. Mobile at 700px: single-column introduction and three calendar columns. No fixed content widths on phones. Doors use different paper colors and occasional arched tops. Natural document scrolling; only dialogs own bounded scrolling.

## Signature
A tilted printed tree postcard with a burgundy 31-day seal; numbered doors each show an original engraved-style SVG object. Details share fine gold linework, muted fills and paper texture.

## Behavior and canonical owners
- Date availability: calendar.js, local device calendar, explicit December 2026 start.
- Progress: app.js readProgress/storage, independent preview key, no completion state.
- Modal: native dialog, modal focus confinement, Escape and close buttons, focus restoration.
- Notifications: app.js notice + shared live status region. Critical save fallback is also inside the dialog.
- Scrollbar: global style.css tokens, visible standards-based scrollbar and WebKit fallback; forced-colors system override.
- Export: export.js createCard, shared by Save and Share. Native file sharing when available; downloadable image fallback.

## States and accessibility
Locked doors remain clickable to explain dates. Available doors have a gold outline, opened doors a cream surface plus explicit text. Color is never the sole status cue. Reduced-motion disables snow, animation and transitions. All actions use buttons or links, with focus-visible and pressed styles. No forms, tables, account, destructive actions or backend exist.

## Updated task typography
User reference: joined handwritten Cyrillic. Task text uses locally bundled Marck Script 400 (Handwriting), 30px desktop / 28px mobile, export up to 76px with adaptive fitting. Dates and display headings retain Festive for hierarchy. Exact reference font name is unknown; Marck Script is a close stylistic substitute.
