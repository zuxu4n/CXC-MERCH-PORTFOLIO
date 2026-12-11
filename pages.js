/* CXC W27 merch: every page in this folder, in the order they should be listed.

   index.html makes a button for each page in this list, and every merch page builds its links to the other pages
   from it, so a page listed here is linked from everywhere. To add a page, put its .html file next to this one and
   add an entry at the end. To give the new page those links too, load this file in it and build them the way
   cxc-microfiber-cloths.html does (look for data-here).

     href     the page file (required)
     title    what the page is called, which is also its button's label (required)
     designs  one entry per design, dealt as a fan of cards on the page's button:
                name   its name, shown when you point at its card
                href   its anchor on the page, like '#d1'
                img    a picture of it on a transparent background, in assets/index/ (without one, it gets a blank card) */
window.CXC_PAGES = [
  {
    href: 'cxc-microfiber-cloths.html',
    title: 'Microfiber cloths',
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
    designs: [
      { name: 'Blue Ribbon',      href: '#d01', img: 'assets/index/goat-blue.webp' },
      { name: 'Goat 0.99',        href: '#d02', img: 'assets/index/goat-goat.webp' },
      { name: 'Uncharted',        href: '#d03', img: 'assets/index/goat-terrain.webp' },
      { name: 'Year of the Goat', href: '#d04', img: 'assets/index/goat-yog.webp' }
    ]
  },
  {
    href: 'cxc-photobooth-strips.html',
    title: 'Photobooth strips',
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
