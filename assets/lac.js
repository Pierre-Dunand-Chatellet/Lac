// Relief du lac d'Annecy (IGN, 512 x 512 points) et outils de la carte.
export const N = 512;
export const LARG = 21.7; // km, est-ouest
export const PROF = 21.1; // km, nord-sud
export const LAC = 447; // altitude du lac, m

export async function chargeRelief() {
  const r = await fetch(new URL('donnees/relief.bin', import.meta.url));
  if (!r.ok) throw new Error('relief introuvable');
  return new Uint16Array(await r.arrayBuffer());
}

// Altitude (m) au point u, v (0..1, v = 0 au nord), interpolée.
export function altitude(alt, u, v) {
  const x = Math.min(Math.max(u, 0), 1) * (N - 1), y = Math.min(Math.max(v, 0), 1) * (N - 1);
  const i = Math.floor(x), j = Math.floor(y), fx = x - i, fy = y - j;
  const i2 = Math.min(i + 1, N - 1), j2 = Math.min(j + 1, N - 1);
  const a = alt[j * N + i], b = alt[j * N + i2], c = alt[j2 * N + i], d = alt[j2 * N + i2];
  return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy;
}

export const uv = ([lat, lon]) => [(lon - 6.05) / 0.28, (45.93 - lat) / 0.19];

export const reduit = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
export const telephone = () => matchMedia('(max-width: 700px)').matches;

// Géométrie Three.js du relief : x est-ouest, z nord-sud (nord négatif), y altitude en km.
export function geometrie(THREE, alt, pas, exa) {
  const n = Math.floor((N - 1) / pas) + 1;
  const g = new THREE.PlaneGeometry(LARG, PROF, n - 1, n - 1);
  g.rotateX(-Math.PI / 2);
  const p = g.attributes.position;
  for (let j = 0; j < n; j++) {
    for (let i = 0; i < n; i++) {
      p.setY(j * n + i, (alt[(j * pas) * N + i * pas] - LAC) / 1000 * exa);
    }
  }
  g.computeVertexNormals();
  return g;
}

// Étiquettes HTML posées sur des points 3D ; renvoie la fonction qui les replace.
export function etiquettes(boite, items) {
  const liste = items.map(({ nom, p, classe }) => {
    const s = document.createElement('span');
    s.textContent = nom;
    if (classe) s.className = classe;
    boite.append(s);
    return { s, p };
  });
  return (camera, v = camera.position.clone()) => {
    for (const e of liste) {
      v.copy(e.p).project(camera);
      const vu = v.z < 1 && Math.abs(v.x) < 0.95 && Math.abs(v.y) < 0.92;
      e.s.classList.toggle('vu', vu);
      if (vu) e.s.style.transform = `translate(${(v.x + 1) / 2 * innerWidth}px, ${(1 - v.y) / 2 * innerHeight}px)`;
    }
  };
}
