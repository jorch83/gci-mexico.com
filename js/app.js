/* GCI · Sitio público: comportamiento con Alpine.js.
   Se carga antes de alpine.min.js (los dos con defer). */
document.addEventListener('alpine:init', () => {
  // Pestaña del buscador del inicio: 'ev' (asistente), 'org' (organizador), 'orgsent' (cotización enviada).
  // Los enlaces a «#cotizar» («¿Organizas un evento?», «Cotiza…») abren la pestaña de organizador.
  Alpine.store('buscador', {
    tab: 'ev',
    init() {
      const revisar = () => { if (location.hash === '#cotizar') this.tab = 'org'; };
      revisar();
      window.addEventListener('hashchange', revisar);
      document.addEventListener('click', (e) => { if (e.target.closest('a[href$="#cotizar"]')) this.tab = 'org'; });
    },
  });

  // Buscador: «Buscar hoteles» lleva a la página del evento elegido
  Alpine.data('buscador', (paginas) => ({
    evento: '',
    get destino() { return paginas[this.evento] || '#hoteles'; },
  }));

  // Hoteles por ciudad con carrusel
  Alpine.data('hoteles', () => ({
    ciudad: 'mty',
    elegir(c) { this.ciudad = c; this.$refs.track.scrollTo({ left: 0 }); },
    mover(dir) { this.$refs.track.scrollBy({ left: dir * 320, behavior: 'smooth' }); },
  }));

  // Botón fijo en móvil: se oculta mientras se ve el buscador
  Alpine.data('barraMovil', () => ({
    oculto: true,
    init() {
      const buscador = document.getElementById('buscador');
      if (!buscador || !('IntersectionObserver' in window)) { this.oculto = false; return; }
      new IntersectionObserver((e) => { this.oculto = e[0].isIntersecting; }, { rootMargin: '-90px 0px 0px 0px' }).observe(buscador);
    },
  }));
});
