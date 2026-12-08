(() => {
  const grid = document.getElementById("art-grid");
  const box = document.getElementById("art-box");
  if (!grid || !box) return;
  // Sections animate with a transform, which would trap a fixed overlay inside them.
  document.body.append(box);
  const img = document.getElementById("art-box-img");
  const strip = document.getElementById("art-box-strip");
  const title = document.getElementById("art-box-title");
  const cap = document.getElementById("art-box-cap");
  const desc = document.getElementById("art-box-desc");
  let photos = [];
  let name = "";
  let lastFocus = null;

  const show = (k) => {
    img.src = `assets/art/${photos[k]}.jpg`;
    img.alt = photos.length > 1 ? `${name} (photo ${k + 1} of ${photos.length})` : name;
    strip.querySelectorAll("button").forEach((b, j) => b.setAttribute("aria-current", j === k ? "true" : "false"));
  };

  const close = () => {
    box.hidden = true;
    document.body.classList.remove("art-box-open");
    img.removeAttribute("src");
    if (lastFocus) lastFocus.focus();
  };

  grid.addEventListener("click", (e) => {
    const tile = e.target.closest(".tile");
    if (!tile) return;
    lastFocus = tile;
    photos = tile.dataset.photos.split(" ").filter(Boolean);
    name = tile.dataset.title || "";
    title.textContent = name;
    cap.textContent = tile.dataset.cap || "";
    desc.textContent = tile.dataset.desc || "";
    desc.hidden = !tile.dataset.desc;
    strip.hidden = photos.length < 2;
    strip.replaceChildren(...photos.map((p, k) => {
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", `Photo ${k + 1}`);
      const t = document.createElement("img");
      t.src = `assets/art/t/${p}.jpg`;
      t.alt = "";
      b.append(t);
      return b;
    }));
    show(0);
    box.hidden = false;
    document.body.classList.add("art-box-open");
    box.querySelector(".art-box-close").focus();
  });

  strip.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (b) show([...strip.children].indexOf(b));
  });

  box.addEventListener("click", (e) => {
    if (e.target === box || e.target.closest(".art-box-close")) close();
  });

  document.addEventListener("keydown", (e) => {
    if (box.hidden) return;
    if (e.key === "Escape") close();
    if (photos.length > 1 && (e.key === "ArrowRight" || e.key === "ArrowLeft")) {
      const cur = [...strip.children].findIndex((b) => b.getAttribute("aria-current") === "true");
      const step = e.key === "ArrowRight" ? 1 : -1;
      show((cur + step + photos.length) % photos.length);
    }
  });

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.querySelectorAll("video[autoplay]").forEach((v) => {
      v.removeAttribute("autoplay");
      v.pause();
      v.controls = true;
    });
  }
})();
