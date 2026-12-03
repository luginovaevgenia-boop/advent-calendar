# Маленькие радости декабря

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

## Approved November 29 reference redesign
Cream paper #fbf4e7, muted red wrapping stripes #9e4632, rounded rectangular central stationery, pine-green ink and burgundy ribbon bows. Main hero uses original locally drawn tree-bows.svg and the calendar is introduced by garland.svg. All task texts and Marck Script are retained. Runtime overrides live in the final reference section of style.css; export.js applies the same stationery theme. build.mjs also generates a self-contained HTML distribution with inline SVG, CSS, fonts and scripts; no folder upload is required for that edition.

## Portrait panel shape contract
User replaced the oval hero postcard with a vertical rounded rectangle (24px desktop / 22px mobile). Hero text panel also has soft corners. The rounded rectangular panel applies consistently to the homepage, all task dialogs and all 31 PNG exports.

## Illustrated task scenes
User approved the homepage and requested livelier task illustrations inspired by supplied textured holiday postcards. First implemented scenes: 01, a serious scarf-wearing cat beside a comically tall mandarin bowl; 02, a long sleepy dog on a chaise under a checked blanket. Both are original editable SVG scenes with clipped pigment patterns, muted fills and colored string lights. Do not copy reference signatures or add copy to the approved task wording. All 31 task scenes are now illustrated in the same textured postcard direction; days 1 and 2 retain the approved artwork. Additional generator: finish_illustrations.py. Generator: illustrated_cards.py.

Task export panel: Canvas roundRect(60,60,960,1800,64), all four corners rounded. Dialog story: border-radius 22px. Do not use ellipses or percentage radii for the beige content panel. Circular author seals and illustrated objects remain circular.

## Return visits and local time
Availability stays device-local as specified by the brief, with separate regression coverage for Asia/Yakutsk and Europe/Moscow. A concise return-guide disclosure explains browser bookmarks and home-screen shortcuts. No automatic notifications, cross-device sync or offline support is implied. Bundled apple-touch-icon supports iPhone home-screen shortcuts.

## Current typography contract (supersedes earlier type choices)
User rejects all serif fonts unless explicitly requested. Use Body / Noto Sans for every UI element, heading, date and countdown. Handwriting / Marck Script remains only for approved expressive task text and the small “для себя” phrase. No serif font files are loaded by runtime CSS or HTML.
CSS :root --type-* tokens own the scale: body 16px, secondary labels 14px, section titles 28px desktop / 24px mobile, responsive main title 32–56px (28–40px mobile), dates 24px, calendar numbers 28px / 24px, task script 30px / 28px. A 12px exception is reserved for compact door state captions, tiny header metadata and seal secondary copy.
Main title, audience subtitle and slogan are centered as one group; countdown remains dynamic and centered beneath. Seal explicitly uses cream #fbf4e7 on burgundy #8e3234, including small text. Export date uses 64px Noto Sans at 1080px canvas width. Decorative imagery and all approved task copy unchanged.

## Layout correction: no decorative overlap
The seal is now a normal-flow flex item BELOW the postcard, separated by 20px (18px mobile). It may never be absolutely positioned over copy. Each calendar door uses three grid rows (date, illustration, state). Dates are centered with separate line-height and padding. All door variants have rounded rectangular corners and no arch, so no date sits beside a curved boundary. style.css has been consolidated into one canonical stylesheet; previous cumulative overrides were removed.

## Latest user-directed title and countdown revision
Main app name remains “Маленькие радости декабря” pending the user's new naming decision. User explicitly requested handwritten main title: use approved Marck Script, no serif. Other UI stays Noto Sans. Countdown has a dedicated centered “До Нового года осталось” caption above the numeric value and grammatically inflected day unit. “Немного волшебства” begins with a capital; its second script line follows immediately in a zero-gap flex column with compact line heights.

## Approved copy cleanup
App name remains «Маленькие радости декабря». Wordmark: «Декабрь для себя». Slogan: «31 повод выдохнуть. Ноль достигаторства». Seal: «31 день для себя». Archive message: «Все окошки открыты. Возвращайся к ним в своём темпе». Locked-day suffix: «Это окошко пока хранит свой сюрприз. Спешить не нужно». The 31 task texts are unchanged.

Latest copy refinement: remove the top wordmark entirely, retaining date aligned right. Keep “31 повод выдохнуть” only as the slogan. Postcard footer: “Праздник начинается с мелочей”. Before December, availability says only “Первое окошко откроется 1 декабря.”

## Latest homepage simplification
Removed hero slogan, text above tree and round seal. Enlarged Marck Script title (48–88px desktop, 43–61px mobile) and cropped the tree SVG viewBox to fill its rectangular card. Preserved “Праздник начинается с мелочей” under the tree. Decorative garlands occupy normal flow in the top-left header, above the calendar and before the footer. Return guidance is now one short Safari/iPhone paragraph, with no Android instructions.

## Full-width garlands
Three full-width instances: first element in header, between hero and calendar, and before footer. All three share the same SVG and auto-height aspect ratio without clipping or maximum-height letterboxing. Cord reaches both edges; complete bulbs are safely inset. New source generator make_garland.py tests each rotated bulb envelope against the 1200×260 viewBox.

## Copy and symmetric stripe refinement
Return-guide heading: “Как добавить календарь на главный экран iPhone”; instruction paragraph unchanged. Calendar eyebrow: “Открывай по одному окошку в день”. Hero uses an odd number of equal alternating bands (31 desktop / 13 mobile), guaranteeing burgundy at both edges across responsive widths.

## Final spacing refinement
Header date precedes garland in flex order so the date does not create a gap below the bulbs. Header garland is translated down by 18% of its own height into the striped hero, with a header stacking context; complete bulbs remain visible. Return-guide bottom padding is 10px desktop / 8px mobile, paragraph margins normalized. Closing star is block-level, 28px line-height, followed by a 12px text gap. Closing section margins reduced to 16px/14px desktop and 12px mobile, raising both quote and lower garland.

## Single hero card
Homepage now has ONE vertical hero-card with one cream background and one rounded border, containing subtitle, handwritten app name, live countdown, tree illustration and its caption. Separate hero-copy, hero-art and postcard panel wrappers and their CSS were removed. Desktop card max-width 640px; mobile width follows the available space. No framed sub-panels. Prior approved typography, reduced copy, stripe symmetry, three garlands and compact closing section retained.

## Homepage-tree home-screen icon
Use the exact tree-bows.svg illustration, centered at safe margins on an opaque #fbf4e7 square. No drawn border, outline or corner rounding; iOS masks corners itself. Favicon and 180px Apple icon share this artwork. apple-touch-icon explicitly references the deployed HTTPS assets/apple-touch-icon-v2.png to avoid old URL caches and data-URI incompatibility. Existing installed shortcuts may need removal and re-addition. Apple shortcut title: “Радости декабря”. Reproducible source: make_icon.mjs.

## Personalized cat markings
User supplied real cat references. All 30 cat scenes use a schematic black tuxedo cat with a small tapered white nose blaze, white chin, white chest/belly patch, white front mittens, white tail tip and muted green-gold irises. White patches follow pose transforms and are naturally hidden under scene props/blankets. Day 1 custom artwork and outstretched paws in days 23/29 updated consistently. Dog scene day 2 unchanged. Runtime contains original vector drawings only, not the reference photographs.


Утверждена рисованная серия: крупные неровные формы, сухая гуашь/линогравюра, минимум деталей, бумажная фактура. Персонаж — чёрная кошка автора с узким белым пятнышком на носу, белыми подбородком, грудкой, рукавичками и кончиком хвоста. Календарь и экспорт используют одни и те же локальные WebP. Домашняя страница не меняется.

Финальная фраза «Пусть в конце этого года останется немного места для тебя» набрана Marck Script, как главный заголовок; сохраняются центрирование и бордовое выделение «для тебя».

## Closed gift covers — current calendar contract
Calendar covers never show task art, even after opening. A small line-drawn bow or star sits above a large centered Marck Script date. style.css --type-day owns its responsive scale; the same Handwriting font is used in the title and tasks. Status remains a separate bottom row. Full personalized cat illustrations are revealed only in the dialog and exported PNG.

## Christmas lighting
Homepage tree SVG has 21 warm pinpoint lights with soft radial halos and staggered 3.4–5.6 second opacity cycles. Page garland bulbs use a restrained 4.8 second halo pulse. No geometry or copy moves. Both SVGs own their animation rules and use prefers-reduced-motion to disable animation while retaining static warm light. No scripts, requests, or animation libraries are required.

## Approved triangular painted homepage tree
Homepage uses assets/hero-tree.svg: a textured naive gouache tree matching the cat illustrations, narrow at top and broad at bottom, burgundy bows and nineteen warm lamps. SVG packages the optimized local painting with precisely aligned opacity-animated halos; reduced motion gives static glow. build.mjs keeps this asset external for fast initial HTML loading. Countdown numeral alone now uses Handwriting, while caption and day unit retain Body. Home-screen icons/favicon and assets/tree-bows.svg retain the earlier tree.

## Transparent tree and slightly denser snow
Tree painting keeps alpha transparency outside the branch silhouette, so no paper rectangle appears inside the hero card. Nineteen aligned animated lamps are retained. Snow increases from 20 to 34 small flakes, 2–4px, retaining slow movement, subdued opacity and reduced-motion exclusion. Hero image URL is versioned to refresh the previous opaque artwork.

## Single image-saving action
Task dialog has one primary button «Сохранить изображение», formerly «Поделиться», retaining the former share action and its image/download-link fallback. Previous separate save action removed at user request. Back-to-calendar remains. Preparing export only disables this single primary action.

## Mirror-symmetric card stripes
Dialog wrapping uses 21 equal alternating vertical bands, dark at both edges. PNG export uses the same 21-band count, with mirrored rounded integer boundaries across 1080px. Centered artwork and cream panel positions are unchanged.

## Real-cat upper-lip markings
All current painted scenes live in assets/painted-v2. Below the existing white nose blaze, the cat has two small upright/diagonal off-white fur wedges hugging the lower side edges of the black nose, with a slim dark philtrum between them. They match the real cat photo; do not render them as horizontal detached moustache strokes. Existing white chin, chest, mittens and tail tip remain. A reflected cat carries the same marking. Original scenes remain archived in assets/painted.

Day 3 sweater correction: cream-and-charcoal striped fabric continues across the entire chest behind the toy fir. Only the toy and background stay green. artwork.js selects 03-sweater.webp and matching thumbnail to bypass the cached earlier version.

Full sweater audit: all 31 scenes checked at enlarged size. Day 19 had another unstriped olive chest panel behind the middle candle; corrected to cream striped knit while preserving the small golden flame halos. Days 3 and 19 use the corrected -sweater asset variants. Remaining 29 sweaters have no comparable color-fill error.

Home-screen instruction now covers Safari and Google Chrome on iPhone. Both use the Share menu; recognize «На экран Домой» / «Добавить на главный экран», then confirm «Добавить». Existing iPhone-only scope retained unless user requests Android. Steps checked against official Chrome Help, answer 15085120 (iOS).

User confirmed both platforms: home-screen guide now has a general phone heading and separate iPhone (Safari/Chrome Share menu) and Android (Chrome three-dot menu) paragraphs. Android mentions both Add-to-home-screen and Install/create-shortcut menu variants. No installation, offline or notification capability is promised.
