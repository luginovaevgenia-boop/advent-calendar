# Проверка реализации

## Выполнено в среде разработки

- `npm test`: обе группы тестов прошли, экспортный тест не пропущен.
- Проверены границы ноября/декабря, полночь внутри декабря, 31 декабря, январь и последующие годы, preview.
- Проверены чтение/запись прогресса, некорректный JSON, неподходящие номера, запрещённый доступ к хранилищу.
- Проверены 31 текст и 31 уникальный локальный SVG.
- Реальная растеризация всех 31 карточки через Canvas-адаптер @napi-rs/canvas: PNG 1080 × 1920. Несколько PNG сохранены в test-output; визуально проверена карточка 16 декабря. Декоративная звезда заменена векторным рисунком, чтобы исключить отсутствующий символ шрифта.
- `node --check` для JS-модулей; сборка статических ресурсов.
- Браузерный предпросмотр НЕ ПРОВЕРЕН: инфраструктура sites-preview вернула ошибку relay readiness для порта 4173. Реальные iOS/Android и системное меню отправки в этой среде недоступны.
- Аудитор premium skill не установлен как локальный исполняемый скрипт; его автоматический аудит не запускался.

## Ручная проверка перед распространением

1. Открыть опубликованную HTTPS-ссылку на iPhone Safari и Android Chrome при ширине 320–430px: нет горизонтального скролла, кнопки доступны, текст читается.
2. Без preview до декабря нажать любую дату: сообщение с датой; закрытие возвращает фокус на окошко.
3. В ?preview=1 открыть 1, 8, 16, 31: точные тексты и различные иллюстрации; закрыть через кнопку и Escape на компьютере.
4. Перезагрузить: открытые окошки остаются открытыми. В обычном режиме тестовые открытия отсутствуют.
5. Сохранить и отправить карточку. Проверить 1080 × 1920, читаемость, отсутствие кнопок и подпись. Отменить отправку — приложение продолжает работать.
6. Проверить запасной вариант скачивания/долгого нажатия при недоступном Web Share.
7. Включить уменьшенное движение: снегопад и анимация дверцы отключены.
8. Открыть клавиатурой: Tab, Enter, Escape; диалоги удерживают фокус и возвращают его.
9. Сменить дату устройства на 1/15/31 декабря и январь: доступ соответствует местной дате; вернуть правильное время.

## Обновление 29 ноября
После изменения дизайна npm test снова прошёл: все 31 PNG успешно отрисованы. Карточка 1 декабря проверена визуально. Проверен синтаксис объединённого JavaScript в самостоятельном HTML; встроены 31 SVG, ёлка, гирлянда и три шрифта. Повторный браузерный предпросмотр заблокирован средой (EPERM на локальном порте); мобильный рендеринг требует ручной проверки. Причина отсутствующей картинки на удалённом GitHub не установлена без URL репозитория, но автономная сборка исключает зависимость от отдельно загруженных файлов иллюстраций.

## Character illustration update
Two original SVG scenes replaced days 1 and 2. npm test passed without skips, including real PNG rendering for all 31 days. Both updated PNGs were visually inspected. Homepage hero design remains unchanged; calendar thumbnails inherit the updated task illustrations.

## Исправление формы карточек
Все 31 PNG повторно отрисованы успешно после замены овала на roundRect. Бежевая панель теперь прямоугольная с радиусом 64px в PNG и 22px в диалоге. Карточка 1 декабря визуально проверена.

## Финальная сборка
- Все 31 индивидуальная SVG-сцена обновлена; общий лист иллюстраций визуально проверен.
- Утверждённые тексты автоматически сверены с исходным списком: совпадают дословно.
- npm test: обе группы прошли, экспорт всех 31 PNG не пропущен.
- Проверка часовых поясов: 30 ноября 15:00 UTC — в Якутске доступен день 1, в Москве ещё 0; 21:00 UTC — в Москве доступен день 1.
- SVG XML, ссылки на встроенные ресурсы, синтаксис модулей и объединённого JavaScript проверены.
- Браузерный рендеринг и системная отправка на реальных телефонах по-прежнему требуют ручной проверки.

## Унификация шрифтов
В интерфейсе и PNG-датах удалён шрифт с засечками, подключается Noto Sans. Рукописный Marck Script заданий сохранён. Проверено отсутствие serif font assets в runtime CSS/HTML, центрирование главного блока и явный светлый цвет обеих строк печати. Экспорт всех 31 карточки прошёл после изменения даты. Главный PNG-макет обновлён как иллюстрация, не браузерный скриншот; ограничения браузерной проверки сохраняются.

## Layout correction after user screenshots
Fixed collisions by moving the seal into normal flow below the postcard and replacing absolute date/illustration/state placement with three dedicated grid rows. Rebuilt from a consolidated stylesheet. Structural checks verified no offsets/transforms on the seal and normal-flow date/status. Calculated illustration row remains >40px at viewport widths 320, 360, 375, 390, 414, 430, 600 and 700px. These are structural/layout-budget checks, NOT browser-rendered geometry checks. npm test passed; all 31 PNG exports passed. Bundle syntax and inline resources verified. sites-preview failed with EPERM on 127.0.0.1:4173; responsive browser screenshots and physical-device testing remain unverified. Old hand-rendered mockups do not verify this revision.

## Live browser verification, latest homepage revision
Published commit 6b5145ca0bdcbf7222fb8dde134e95d5d3fe3ba3 inspected in real Chromium through Cloud desktop. Desktop viewport 1180px, narrow viewports 400px and 333px (ordinary window sizing and browser zoom). No horizontal overflow: scrollWidth 1170/392/327 respectively. All active images loaded. All 31 calendar date/illustration/state rows checked for separation at 400px; date separation verified at 333px. Locked day shows its correct-date dialog. Preview day 31 opens its correct task; PNG export preparation completes (Save becomes enabled); preview opened-state survives reload. Returned to normal URL and restored desktop window/zoom. The browser screenshot clipping API produced an incorrectly cropped artifact under browser zoom; it is not a deliverable. Visual verification used full-viewport captures and DOM geometry. iPhone Safari and system file sharing still not tested on physical devices.

## Full-width garland correction
Commit 8334b42444a259aa7f19e342783ffbd10c2e6efa published. SVG generator validates all 13 rotated bulb envelopes inside its viewBox and all glass silhouettes are closed. Actual Chromium inspection: all three garlands start at left=0 and span the document width; at 333px narrow viewport each measures 326.67px (remaining width is browser scrollbar), document scrollWidth=327, no horizontal overflow. Desktop inspected with complete visible top bulbs. All three images loaded. Browser window/zoom restored after inspection.

## Spacing verification
Published commit 1e60d86cfee70bca35245a4d4ba9b99d270eb7d8 inspected in Chromium on desktop and 400px CSS viewport. Top garland box extends 15px into hero at mobile width; screenshot confirms several complete bulbs touch the stripe boundary. Closing gaps measured: instruction-to-star 20px, star-to-quote 12px, quote-to-bottom-garland 12px. Screenshot inspected for readability and complete lamps; no horizontal overflow. Browser zoom and window restored.

## Single-card homepage verification
Commit ea4d7a84e3832c981340ba60e8b44ed4ab8d0efb deployed successfully. Real Chromium checks: one hero-card, zero old hero-copy/hero-art/postcard wrappers; title/timer/tree are children of that single card. At viewport 400px, card width 352px and all content bounding rectangles fit inside; scrollWidth 392px. At 333px, card width 286.67px and scrollWidth 327px. Tree loaded, figure has zero border and transparent background. Screenshots inspected at title/timer and tree/caption portions. Desktop and mobile zoom restored.

## Home-screen icon
Regenerated SVG favicon and opaque 180×180 Apple icon from exact homepage artwork. Pixel checks confirm paper-colored edges/corners and no drawn frame. Inspected 180px and 60px raster versions. iOS home-screen mask/refresh cannot be verified on a physical iPhone here; existing icons may require re-adding.

## Icon stem continuity
Extended the trunk upward from y=360 to y=315 behind lower foliage in the shared homepage SVG. Regenerated all icon formats and versioned Apple URL v3. Flood-fill pixel continuity checks from lower trunk to foliage pass at 180px and 60px; inspected actual 180px icon.

## Personalized cat verification
All 30 cat SVGs checked for all five named white-marking groups, SVG XML parsed, and 31 task texts compared against the original list (unchanged). npm test passed all 6 tests, including real 1080×1920 PNG generation for all 31 days. Inspected day 1, day 31 and the full illustration contact sheet. Dog scene retained.

## Рисованная серия, 29 ноября 2026

- Все 31 исходных текста дословно сверены с make_assets.py.
- npm test: календарь, полночь Москвы/Якутска, malformed localStorage, 31 уникальное полное WebP и 31 миниатюра, 31 настоящий PNG 1080×1920 — успешно.
- Chromium/Playwright: ширины 320, 390, 768, 1440 — без горизонтального переполнения. Открыты дни 1/8/13/16/31 в preview, дождались готовности Canvas; PNG скачан настоящим браузером; прогресс пережил reload; обычный режим до декабря показывает блокировку.
- Визуально просмотрены вся серия PNG, мобильная главная, карточка и подвал. Финальная фраза использует Handwriting/Marck Script, как заголовок.
- Полные рисунки и миниатюры локальны и загружаются по мере необходимости. Главная сохраняет согласованную единую плашку.
- Системное меню iOS/Android зависит от устройства: наличие navigator.canShare проверяется, предусмотрен fallback на PNG/долгое нажатие. Физический iPhone не использовался для этого прогона.


Обложки с цифрами: в Chromium проверены ширины 320/390/768/1440, открытие 5 карточек, PNG и прогресс. До открытия ни одного запроса к assets/painted не происходит. Числа используют локальный Handwriting; рисунки открываются только в диалоге.

Анимация: Chromium подтвердил активные CSS-анимации в SVG ёлки и гирлянды, при prefers-reduced-motion все они отключены. Проверена мобильная главная с встроенными SVG. Светящиеся точки остаются на кроне, без изменения размеров и положения рисунка.

Новая треугольная ёлка: проверены активные анимации в assets/hero-tree.svg и их отключение при reduced motion; подписи и единица таймера используют Body, только число — Handwriting. Пройдены браузерные проверки 320/390/768/1440, 5 карточек, PNG и прогресс. Иконки телефона не входят в изменения.

Прозрачная ёлка и снег: фон WebP имеет альфа-канал и нулевую непрозрачность по краям. Главная визуально проверена без прямоугольной подложки. В Chromium 34 снежинки, в reduced motion — 0; анимация ламп отключается в том же режиме.

Единственная кнопка сохранения: Chromium подтвердил отсутствие #save, единственную основную кнопку «Сохранить изображение» (#share), передачу PNG в прежний navigator.share и скачивание через fallback-ссылку. Пройдены 320/390/768/1440, 5 карточек, PNG, localStorage и закрытые даты (время теста фиксировано). Все 31 экспортированный PNG проверены по строке фона: классификация тёмных/светлых полос зеркально симметрична, оба внешних края тёмные. Актуальный data.js взят из main 3577cd0 и сохранён без изменений.

Белые отметины по фотографии: все 31 иллюстрация отредактированы в image_gen; проверены мордочки в увеличении, включая две мордочки в зеркальной сцене. Первый вариант с горизонтальными черточками отклонён и не публиковался. Утверждены короткие белые участки шерсти по бокам нижней части носа. npm test подтвердил 31 полноценный PNG 1080×1920 и полный набор локальных WebP/миниатюр. Chromium проверил 320/390/768/1440, открытие карточек, сохранение PNG и прогресса; полосы PNG остаются зеркально симметричными. Новый каталог painted-v2 исключает показ старых иллюстраций из кеша. Тексты, иконки и остальные элементы сайта не менялись.

3 декабря, свитер: зелёный участок груди исправлен на кремовую ткань с тёмными вертикальными полосками; ёлочка-игрушка и фон сохраняют зелёный цвет. Полная серия PNG прошла npm test, исправленная третья карточка открыта и скачана в Chromium как PNG 1080×1920. Новый путь 03-sweater.webp обходит кеш предыдущего рисунка.

Полная визуальная проверка свитеров: просмотрены все 31 иллюстрация на увеличенных листах sweater-audit-01/07/13/19/25/31.jpg. Аналогичная ошибка найдена только дополнительно на 19 декабря (оливковая грудь за свечой); исправлена на кремовую полосатую ткань с сохранением круглых золотистых ореолов у пламени. Остальные 29 свитеров без таких заливок. npm test повторно прошёл для всей серии; обе исправленные карточки 3/19 открыты и скачаны в Chromium как PNG 1080×1920.

Инструкция Chrome для iPhone: последовательность сверена с официальной справкой Google https://support.google.com/chrome/answer/15085120?co=GENIE.Platform%3DiOS&hl=ru . В Chromium проверены наличие названия Chrome, переносы текста и отсутствие горизонтального переполнения на ширинах 320/390. Сама системная команда добавления на экран не эмулировалась.

По подтверждению пользователя добавлены оба устройства: Chrome/Safari на iPhone и Chrome на Android. Android-путь сверён с https://support.google.com/chrome/answer/15085120?co=GENIE.Platform%3DAndroid&hl=ru ; перечислены оба варианта названия пункта меню. Заголовок раздела теперь общий для телефона, платформы выделены отдельно.
