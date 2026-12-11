/* CXC W27 merch: every page in this folder, in the order they should be listed.

   index.html builds its contents and its cutting mat from this list, and every merch page builds its links to the
   other pages from it, so a page listed here is linked from everywhere. To add a page, put its .html file next to
   this one and add an entry at the end. To give the new page those links too, load this file in it and build them
   the way cxc-microfiber-cloths.html does (look for data-here).

   Only href and title are required. Leave anything else out and the index simply doesn't show it.
     href     the page file
     title    what the page is called
     item     what the thing is, in a few words
     size     its printed size, written the way people should read it
     mm       [width, height] of one piece in millimetres, so the index can draw it to scale
     blurb    a sentence or two, lowercase, in the voice of the pages
     mat      {cols}: how many designs sit side by side on the index's cutting mat (default 6)
     designs  one entry per design:
                name   its name on the page
                href   its anchor on the page, like '#d1'
                img    a picture of it on a transparent background (assets/index/)
                flat   a flat, top-down picture for the cutting mat, if img isn't one
                mm     [width, height] when this picture's size differs from the page's mm */
window.CXC_PAGES = [
  {
    href: 'cxc-microfiber-cloths.html',
    title: 'Microfiber cloths',
    item: 'Screen and lens cloth',
    size: '150 × 180 mm',
    mm: [150, 180],
    blurb: 'six cloths for wiping laptop screens and glasses: a terrain map, a spec sheet, a hard refresh, a git log, a detector and a loss landscape.',
    mat: { cols: 6 },
    designs: [
      { name: 'Terrain',     href: '#d1', img: 'assets/index/cloth-terrain.webp' },
      { name: 'Spec sheet',  href: '#d2', img: 'assets/index/cloth-spec.webp' },
      { name: 'Clear cache', href: '#d3', img: 'assets/index/cloth-cache.webp' },
      { name: 'Runtime',     href: '#d4', img: 'assets/index/cloth-runtime.webp' },
      { name: 'Inference',   href: '#d5', img: 'assets/index/cloth-inference.webp' },
      { name: 'Descent',     href: '#d6', img: 'assets/index/cloth-descent.webp' }
    ]
  },
  {
    href: 'cxc-goat-ribbons.html',
    title: 'Goat ribbons',
    item: 'Printed satin bow for the goat plush',
    size: '16 and 22 mm ribbon',
    mm: [40, 60],
    blurb: 'four printed ribbons, each tied in a bow on the goat plush: best in show, goat 0.99, uncharted and year of the goat.',
    mat: { cols: 1 },
    designs: [
      { name: 'Blue Ribbon',      href: '#d01', img: 'assets/index/goat-blue.webp',    flat: 'assets/index/ribbon-blue.webp',    mm: [282.8, 22] },
      { name: 'Goat 0.99',        href: '#d02', img: 'assets/index/goat-goat.webp',    flat: 'assets/index/ribbon-goat.webp',    mm: [218.8, 16] },
      { name: 'Uncharted',        href: '#d03', img: 'assets/index/goat-terrain.webp', flat: 'assets/index/ribbon-terrain.webp', mm: [218.8, 16] },
      { name: 'Year of the Goat', href: '#d04', img: 'assets/index/goat-yog.webp',     flat: 'assets/index/ribbon-yog.webp',     mm: [264.7, 22] }
    ]
  },
  {
    href: 'cxc-photobooth-strips.html',
    title: 'Photobooth strips',
    item: 'Photobooth print with three frames',
    size: '2 × 6 in',
    mm: [50.8, 152.4],
    blurb: 'nine strips for the booth, each a data-science artifact in disguise. load your own photos into all of them, then export one for the booth software.',
    mat: { cols: 9 },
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
  }
];
