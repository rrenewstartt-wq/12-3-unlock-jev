// Monserrat, Buenos Aires, 1979: the stairwell of an apartment building.
// Entrance door (+z) → ground hall → one flight of stairs up (−z) → landing with two neighbours' doors.
// A woman lies on the landing (silhouette only, no symptoms). The visitor carries a paper package (the amber object).
// opts: { camera, show: { fallen, neighbors, visitor }, visitor: { path: [[t,x,z],...], y, face }, cues: { door, doorsOpen, glow } }
import { THREE, C, makeRenderer, mannequinMaterial, makeFigure, poseStanding, cameraAt, applyCamera, clamp01, ease } from "./world.js";

export const STAIR = { z0: 0.0, steps: 10, rise: 0.17, run: 0.28, width: 1.3 };
export const LANDING_Y = STAIR.steps * STAIR.rise; // 1.7
const LANDING_Z0 = STAIR.z0 - STAIR.steps * STAIR.run; // -2.8

export function createMonserrat(stage, opts) {
  const bg = "#1C1E21";
  const renderer = makeRenderer(stage, bg);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(bg);
  scene.fog = new THREE.FogExp2(bg, 0.045);
  const camera = new THREE.PerspectiveCamera(34, 1920 / 1080, 0.05, 200);
  const show = Object.assign({ fallen: true, neighbors: false, visitor: false }, opts.show || {});
  const cue = opts.cues || {};

  // ---- light: cold daylight from the street door, one warm bulb over the landing, dim fill.
  scene.add(new THREE.HemisphereLight("#7E8A99", "#2a2622", 0.5));
  const bulb = new THREE.PointLight("#FFD9A8", 13, 10, 1.5);
  bulb.position.set(0.2, LANDING_Y + 2.1, -3.6);
  bulb.castShadow = true;
  bulb.shadow.mapSize.set(1024, 1024);
  bulb.shadow.bias = -0.002;
  scene.add(bulb);
  const day = new THREE.SpotLight("#C9D6E6", 0, 16, 0.7, 0.6, 1.2);
  day.position.set(0, 2.1, 6.4);
  day.target.position.set(0, 0, 1.0);
  day.castShadow = true;
  day.shadow.mapSize.set(1024, 1024);
  scene.add(day, day.target);

  const mat = (c, r = 0.9, extra = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: r }, extra));
  const box = (w, h, d, m, x, y, z, parent = scene) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
    b.position.set(x, y, z);
    b.castShadow = b.receiveShadow = true;
    parent.add(b);
    return b;
  };

  // ---- architecture
  const floorM = mat("#4A4540", 0.8);
  const wallM = mat("#5A5650", 0.95);
  const wainM = mat("#3E3A35", 0.85); // darker lower wall band
  box(4.6, 0.1, 9.4, floorM, 0, -0.05, 1.4); // ground hall floor (z −3.3 … 6.1)
  box(4.6, 0.1, 2.0, floorM, 0, LANDING_Y - 0.05, -3.8); // landing slab
  box(0.2, 7, 11, wallM, -2.3, 3.5, 0.9); // left wall
  box(0.2, 7, 11, wallM, 2.3, 3.5, 0.9); // right wall
  box(4.6, 7, 0.2, wallM, 0, 3.5, -4.9); // back wall
  box(0.05, 1.1, 11, wainM, -2.19, 0.55, 0.9);
  box(0.05, 1.1, 11, wainM, 2.19, 0.55, 0.9);
  box(4.6, 0.2, 11, mat("#2E2C29"), 0, 5.2, 0.9); // ceiling
  // Stairs: solid treads with darker nosing.
  const tread = mat("#6A645C", 0.7);
  const nose = mat("#2F2C28", 0.6);
  for (let i = 0; i < STAIR.steps; i++) {
    const y = (i + 1) * STAIR.rise;
    const z = STAIR.z0 - (i + 0.5) * STAIR.run;
    box(STAIR.width, y, STAIR.run, tread, 0.35, y / 2, z);
    box(STAIR.width, 0.025, 0.04, nose, 0.35, y + 0.012, z + STAIR.run / 2 - 0.02);
  }
  // Iron railing on the open (left) side of the flight.
  const iron = mat("#1A1A1A", 0.5, { metalness: 0.4 });
  const railX = 0.35 - STAIR.width / 2;
  for (let i = 0; i <= STAIR.steps; i += 2) {
    const y = i * STAIR.rise;
    box(0.025, 0.9, 0.025, iron, railX, y + 0.45, STAIR.z0 - i * STAIR.run);
  }
  const railLen = Math.hypot(STAIR.steps * STAIR.run, LANDING_Y);
  const rail = box(0.05, 0.04, railLen, iron, railX, LANDING_Y / 2 + 0.9, STAIR.z0 - (STAIR.steps * STAIR.run) / 2);
  rail.rotation.x = Math.atan2(LANDING_Y, STAIR.steps * STAIR.run);
  box(0.05, 0.04, 2.0, iron, railX, LANDING_Y + 0.9, LANDING_Z0 - 1.0); // landing rail

  // Doors: street door (front, +z) and two flat doors on the landing. Each door has a glow plane behind its leaf
  // (daylight / a lit flat) that shows as the leaf swings open.
  const doorM = mat("#4B3A2A", 0.7);
  const knobM = mat("#B8A27A", 0.4, { metalness: 0.6 });
  const hinged = (w, h, x, y, z, rotY) => {
    const pivot = new THREE.Group();
    pivot.position.set(x, y, z);
    pivot.rotation.y = rotY;
    scene.add(pivot);
    box(w, h, 0.06, doorM, w / 2, h / 2, 0, pivot);
    const knob = new THREE.Mesh(new THREE.SphereGeometry(0.03, 10, 8), knobM);
    knob.position.set(w - 0.1, h / 2, 0.05);
    pivot.add(knob);
    return pivot;
  };
  const glow = (w, h, x, y, z, rotY) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: "#000000" }));
    m.position.set(x, y, z);
    m.rotation.y = rotY;
    scene.add(m);
    return m;
  };
  // Street door: closed leaf spans x −0.6 … 0.6 at z 6.0, swings inward.
  const street = hinged(1.2, 2.3, 0.6, 0, 6.0, Math.PI);
  const streetGlow = glow(1.2, 2.3, 0, 1.15, 6.06, Math.PI);
  // Landing doors, leaf 7 cm off the wall, glow plane between leaf and wall.
  const doorL = hinged(0.95, 2.15, -2.12, LANDING_Y, -3.0, Math.PI / 2); // spans z −3.0 … −3.95
  const doorR = hinged(0.95, 2.15, 2.12, LANDING_Y, -4.0, -Math.PI / 2); // spans z −4.0 … −3.05
  const warm = [
    { plane: glow(0.95, 2.15, -2.185, LANDING_Y + 1.075, -3.475, Math.PI / 2), light: new THREE.PointLight("#FFC27A", 0, 4, 1.8) },
    { plane: glow(0.95, 2.15, 2.185, LANDING_Y + 1.075, -3.525, -Math.PI / 2), light: new THREE.PointLight("#FFC27A", 0, 4, 1.8) },
  ];
  warm[0].light.position.set(-1.7, LANDING_Y + 1.3, -3.5);
  warm[1].light.position.set(1.7, LANDING_Y + 1.3, -3.5);
  warm.forEach((w) => scene.add(w.light));

  // ---- figures (faceless, no features)
  const skin = mannequinMaterial("#B9B4AC");
  const skinDim = mannequinMaterial("#5E5B57");
  const coat = (color, len = 0.78) => {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.27, len, 20, 1, true), mat(color, 0.95, { side: THREE.DoubleSide }));
    m.position.y = -len / 2 + 0.12;
    m.castShadow = true;
    return m;
  };

  // The woman on the landing: a standing figure laid on its back (head toward the back wall), seen only from afar.
  const fallen = makeFigure(skinDim, { top: mat("#3A3740"), bottom: mat("#3A3740") });
  poseStanding(fallen);
  fallen.pelvis.add(coat("#3A3740", 0.62));
  fallen.armL.sh.rotation.z = -0.5;
  fallen.armR.sh.rotation.z = 0.35;
  const fallenG = new THREE.Group();
  fallen.root.rotation.x = -Math.PI / 2;
  fallen.root.position.y = 0.14;
  fallenG.add(fallen.root);
  fallenG.position.set(0.05, LANDING_Y, LANDING_Z0 - 0.15);
  fallenG.rotation.y = 0.5;
  fallenG.visible = show.fallen;
  scene.add(fallenG);

  // Neighbours at the two landing doors.
  const neighbors = [[-1.55, -3.15, 1.2], [1.55, -3.95, -1.3]].map(([x, z, ry], i) => {
    const f = makeFigure(skin, { top: mat(i ? "#5C5A52" : "#6A5E52"), bottom: mat("#3F3D3A") });
    poseStanding(f, 0.05);
    f.root.position.set(x, LANDING_Y, z);
    f.root.rotation.y = ry;
    f.root.visible = show.neighbors;
    scene.add(f.root);
    return f;
  });

  // The visitor: long coat, the package in her right hand.
  const vis = makeFigure(skin, { top: mat("#2F3138"), bottom: mat("#2F3138"), shoe: mat("#1A1A1A") });
  poseStanding(vis);
  vis.pelvis.add(coat("#2F3138", 0.86));
  vis.root.visible = show.visitor;
  scene.add(vis.root);
  const pkgMat = mat("#C9B48E", 0.85, { emissive: C.amber, emissiveIntensity: 0 });
  const pkg = new THREE.Group();
  const parcel = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.11, 0.18), pkgMat);
  parcel.castShadow = true;
  pkg.add(parcel);
  const string = mat("#6B4A2F", 0.8);
  [0, Math.PI / 2].forEach((r) => {
    const s = new THREE.Mesh(new THREE.BoxGeometry(r ? 0.27 : 0.012, 0.115, r ? 0.012 : 0.19), string);
    pkg.add(s);
  });
  const bow = new THREE.Mesh(new THREE.TorusGeometry(0.025, 0.006, 6, 12), string);
  bow.position.y = 0.06;
  bow.rotation.x = Math.PI / 2;
  pkg.add(bow);
  // Hung from the right hand by its string.
  pkg.position.set(0, -0.44, 0.02);
  vis.armR.el.add(pkg);
  vis.armR.sh.rotation.set(0.0, 0, 0.12);
  vis.armR.el.rotation.set(0, 0, 0);

  // Visitor path: [[t, x, z], ...] — walks between keys (eased), stands still between equal keys. y: floor height.
  const vo = opts.visitor || {};
  const path = vo.path || [[0, 0.35, 5.2]];
  const keys = opts.camera;
  function visitorAt(t) {
    if (t <= path[0][0]) return { x: path[0][1], z: path[0][2], moving: 0, dir: null };
    for (let i = 0; i < path.length - 1; i++) {
      const [ta, xa, za] = path[i];
      const [tb, xb, zb] = path[i + 1];
      if (t <= tb) {
        const e = ease.sine(clamp01((t - ta) / (tb - ta)));
        const still = Math.hypot(xb - xa, zb - za) < 1e-3;
        return { x: xa + (xb - xa) * e, z: za + (zb - za) * e, moving: still ? 0 : 1, dir: still ? null : Math.atan2(xb - xa, zb - za) };
      }
    }
    const l = path[path.length - 1];
    return { x: l[1], z: l[2], moving: 0, dir: null };
  }
  // Facing at time t = direction of the last walked segment before t (else vo.face).
  function facingAt(t) {
    let f = vo.face ?? Math.PI;
    for (let i = 0; i < path.length - 1; i++) {
      const [ta, xa, za] = path[i];
      const [, xb, zb] = path[i + 1];
      if (ta > t) break;
      if (Math.hypot(xb - xa, zb - za) > 1e-3) f = Math.atan2(xb - xa, zb - za);
    }
    return f;
  }

  function render(t) {
    // Street door opens at cue.door (daylight in), closes 2.4 s later.
    const dOpen = ease.inOut(clamp01((t - (cue.door ?? 99)) / 0.8)) * (1 - ease.inOut(clamp01((t - (cue.door ?? 99) - 2.4) / 0.9)));
    street.rotation.y = Math.PI - 1.2 * dOpen;
    streetGlow.material.color.set("#0E0F11").lerp(new THREE.Color("#D7E1EC"), dOpen);
    day.intensity = 55 * dOpen;
    // Neighbours' doors swing open at cue.doorsOpen; warm light spills onto the landing.
    const nOpen = ease.out(clamp01((t - (cue.doorsOpen ?? 99)) / 0.9));
    doorL.rotation.y = Math.PI / 2 - 1.3 * nOpen;
    doorR.rotation.y = -Math.PI / 2 - 1.3 * nOpen;
    warm.forEach((w) => {
      w.plane.material.color.set("#FFCF8E").multiplyScalar(nOpen);
      w.light.intensity = 6 * nOpen;
    });
    neighbors.forEach((f, i) => {
      const a = clamp01((t - (cue.doorsOpen ?? 99) - 0.5 - i * 0.3) / 0.6);
      f.root.visible = show.neighbors && a > 0;
      f.root.position.x = (i ? 1.55 : -1.55) * (1 - 0.15 * ease.out(a)) + (i ? 0.25 : -0.25) * (1 - ease.out(a));
    });
    if (show.visitor) {
      const p = visitorAt(t);
      vis.root.position.set(p.x, vo.y ?? 0, p.z);
      vis.root.rotation.y = p.dir ?? facingAt(t);
      const moving = p.moving;
      const ph = t * 6.2;
      vis.legL.hp.rotation.x = 0.32 * Math.sin(ph) * moving;
      vis.legR.hp.rotation.x = -0.32 * Math.sin(ph) * moving;
      vis.legL.kn.rotation.x = 0.25 * Math.max(0, -Math.sin(ph)) * moving;
      vis.legR.kn.rotation.x = 0.25 * Math.max(0, Math.sin(ph)) * moving;
      vis.armL.sh.rotation.x = -0.22 * Math.sin(ph) * moving;
      vis.pelvis.position.y = 1.0 + 0.015 * Math.abs(Math.cos(ph)) * moving;
      pkg.rotation.z = 0.08 * Math.sin(ph) * moving;
    }
    pkgMat.emissiveIntensity = 0.85 * ease.out(clamp01((t - (cue.glow ?? 99)) / 0.6));
    applyCamera(camera, cameraAt(keys, t));
    renderer.render(scene, camera);
  }
  return render;
}
