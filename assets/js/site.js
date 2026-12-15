// Pulse5G · pequeñas mejoras progresivas: la página funciona sin este archivo.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Borde de la barra al desplazarse
  const nav = document.getElementById("nav");
  if (nav) {
    const onScroll = () => nav.classList.toggle("scrolled", scrollY > 8);
    addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Aparición suave al entrar en pantalla, escalonada dentro de cada bloque
  const items = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("in"));
  } else {
    const groups = new Map();
    items.forEach((el) => {
      const parent = el.parentElement;
      const index = groups.get(parent) ?? 0;
      groups.set(parent, index + 1);
      el.style.setProperty("--delay", `${Math.min(index, 5) * 0.08}s`);
    });
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          // La galería aparece entera: sus tarjetas fuera de pantalla a la
          // derecha no cruzarían nunca el borde de la ventana.
          const targets = entry.target.matches(".gallery")
            ? entry.target.querySelectorAll(".reveal")
            : [entry.target];
          targets.forEach((el) => el.classList.add("in"));
          io.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.12 }
    );
    const observed = new Set();
    items.forEach((el) => {
      const target = el.closest(".gallery") || el;
      if (!observed.has(target)) {
        observed.add(target);
        io.observe(target);
      }
    });
  }

  // Flechas de la galería de funciones
  const gallery = document.querySelector(".gallery");
  const buttons = document.querySelectorAll("[data-gallery]");
  if (gallery && buttons.length) {
    const update = () => {
      const max = gallery.scrollWidth - gallery.clientWidth - 2;
      buttons.forEach((b) => {
        const dir = Number(b.dataset.gallery);
        b.disabled = dir < 0 ? gallery.scrollLeft <= 2 : gallery.scrollLeft >= max;
      });
      const hidden = max <= 0;
      buttons[0].parentElement.style.visibility = hidden ? "hidden" : "";
    };
    buttons.forEach((b) =>
      b.addEventListener("click", () => {
        const card = gallery.querySelector(".card");
        const step = card ? card.getBoundingClientRect().width + 20 : 320;
        gallery.scrollBy({ left: Number(b.dataset.gallery) * step, behavior: reduced ? "auto" : "smooth" });
      })
    );
    gallery.addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    update();
  }
})();
