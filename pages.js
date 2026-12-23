/* CXC W27 merch: every page in this folder, in the order they should be listed.

   index.html makes a button for each page in this list, and the top bar of every merch page (nav.js) lists them
   all, so a page listed here is linked from everywhere. To add a page, put its .html file next to this one and add
   an entry at the end. To give the new page the same top bar, link nav.css in its <head> and start its <body> with
     <header class="cxnav" data-here="its-file.html"></header><script src="pages.js"></script><script src="nav.js"></script>

     href     the page file (required)
     title    what the page is called, which is also its button's label (required)
     short    a shorter name for the top bar on a phone (optional)
     designs  one entry per design, dealt as a fan of cards on the page's button:
                name   its name, shown when you point at its card
                href   which design it is on its page, like '#runtime': the page opens at its top with that design
                       first. Use a name no element on the page has as its id, or the browser jumps down to it
                img    a picture of it on a transparent background, in assets/index/ (without one, it gets a blank card) */
window.CXC_PAGES = [
  {
    href: 'cxc-microfiber-cloths.html',
    title: 'Microfiber cloths',
    short: 'Cloths',
    designs: [
      { name: 'Terrain',     href: '#terrain',   img: 'assets/index/cloth-terrain.webp' },
      { name: 'Spec sheet',  href: '#spec',      img: 'assets/index/cloth-spec.webp' },
      { name: 'Clear cache', href: '#cache',     img: 'assets/index/cloth-cache.webp' },
      { name: 'Runtime',     href: '#runtime',   img: 'assets/index/cloth-runtime.webp' },
      { name: 'Inference',   href: '#inference', img: 'assets/index/cloth-inference.webp' },
      { name: 'Descent',     href: '#descent',   img: 'assets/index/cloth-descent.webp' }
    ]
  },
  {
    href: 'cxc-goat-ribbons.html',
    title: 'Goat ribbons',
    short: 'Ribbons',
    designs: [
      { name: 'Year of the Goat', href: '#year-of-the-goat', img: 'assets/index/goat-yog.webp' },
      { name: 'Pinstripe',        href: '#pinstripe',        img: 'assets/index/goat-blue.webp' },
      { name: 'Heat Map',         href: '#heat-map',         img: 'assets/index/goat-goat.webp' },
      { name: 'Contour Map',      href: '#contour-map',      img: 'assets/index/goat-terrain.webp' }
    ]
  },
  {
    href: 'cxc-photobooth-strips.html',
    title: 'Photobooth strips',
    short: 'Strips',
    designs: [
      { name: 'df.head(3)',      href: '#notebook',     img: 'assets/index/strip-notebook.webp' },
      { name: '35mm',            href: '#film',         img: 'assets/index/strip-film.webp' },
      { name: 'goat 0.99',       href: '#detector',     img: 'assets/index/strip-detector.webp' },
      { name: 'git log --graph', href: '#git-log',      img: 'assets/index/strip-git-log.webp' },
      { name: 'maximize smiles', href: '#descent',      img: 'assets/index/strip-descent.webp' },
      { name: 'uncharted',       href: '#uncharted',    img: 'assets/index/strip-uncharted.webp' },
      { name: 'holo badge',      href: '#holo-badge',   img: 'assets/index/strip-holo-badge.webp' },
      { name: 'circuit',         href: '#circuit',      img: 'assets/index/strip-circuit.webp' },
      { name: 'field survey',    href: '#field-survey', img: 'assets/index/strip-field-survey.webp' }
    ]
  },
  {
    href: 'cxc-stickers.html',
    title: 'Stickers',
    designs: [
      { name: '0.51',        href: '#detect', img: 'assets/index/sticker-detect.webp' },
      { name: 'I Demoed',    href: '#demoed', img: 'assets/index/sticker-demoed.webp' },
      { name: 'On Brand',    href: '#brand',  img: 'assets/index/sticker-brand.webp' },
      { name: 'Foil Header', href: '#foil',   img: 'assets/index/sticker-foil.webp' },
      { name: 'Strata',      href: '#strata', img: 'assets/index/sticker-strata.webp' }
    ]
  },
  {
    href: 'cxc-clear-pouches.html',
    title: 'Clear pouches',
    short: 'Pouches',
    // left to right as the fan lies: the fifth of the nine lies on top. The page itself shows them by number,
    // 01 Long C to 09 Outliers
    designs: [
      { name: 'Outliers',         href: '#outliers',         img: 'assets/index/pouch-outliers.webp' },
      { name: 'Handle With Care', href: '#handle-with-care', img: 'assets/index/pouch-handle-with-care.webp' },
      { name: 'Long C',           href: '#long-c',           img: 'assets/index/pouch-long-c.webp' },
      { name: 'Tab',              href: '#tab',              img: 'assets/index/pouch-tab.webp' },
      { name: 'Double',           href: '#double',           img: 'assets/index/pouch-double.webp' },
      { name: 'Tape',             href: '#tape',             img: 'assets/index/pouch-tape.webp' },
      { name: 'Corners',          href: '#corners',          img: 'assets/index/pouch-corners.webp' },
      { name: 'Peek',             href: '#peek',             img: 'assets/index/pouch-peek.webp' },
      { name: 'stuff.zip',        href: '#stuff-zip',        img: 'assets/index/pouch-stuff-zip.webp' }
    ]
  }
];
