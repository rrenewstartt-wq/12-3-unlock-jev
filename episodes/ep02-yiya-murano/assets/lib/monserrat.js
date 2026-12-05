// Monserrat, Buenos Aires, 1979: the stairwell of an apartment building (재현 — a generic building, not the real one).
// Entrance door (+z) → ground hall → one flight of stairs up (−z) → landing with two neighbours' doors.
// A woman lies on the landing (seen from afar, no symptoms). The visitor carries a paper package (the amber object).
//
// Look: CC0 photo textures (Poly Haven concrete_wall_008, dark_wood), realistic faceless figures (Quaternius CC0),
// one bare bulb over the landing as the key light, cold daylight from the street door, deep shadows, a handheld camera.
// Textures and figures load asynchronously; the scene registers window.__hf.buildReady so frames are captured only
// once everything is drawable. Every frame is a pure function of t.
//
// opts: { camera, show: { fallen, neighbors, visitor }, visitor: { path: [[t,x,z],...], y, face },
//         cues: { door, doorsOpen, glow }, sway }
import { THREE, C, makeRenderer, cameraAt, applyCamera, clamp01, ease } from "./world.js";
import { loadFigure, poseArmsDown, settle, turn, saveRest, restore, walk } from "./figures.js";

export const STAIR = { z0: 0.0, steps: 10, rise: 0.17, run: 0.28, width: 1.3 };
export const LANDING_Y = STAIR.steps * STAIR.rise; // 1.7
const LANDING_Z0 = STAIR.z0 - STAIR.steps * STAIR.run; // -2.8
const CEIL = 4.5;
const FIG = "assets/figures/Superhero_Female_FullBody.gltf";

// Muted 1979 palettes (vertex colours). Faceless matte skin.
const WOMAN = { skin: "#a3958a", hair: "#2a2420", shoes: "#1c1a18", tie: "#000000", legs: "#4a403a" };
const PALS = {
  visitor: { ...WOMAN, jacket: "#2c2b30", trousers: "#2c2b30", shirt: "#4a4744" },
  fallen: { ...WOMAN, skin: "#7a7069", jacket: "#3b3842", trousers: "#3b3842", shirt: "#55515a" },
  neighborA: { ...WOMAN, hair: "#5e5650", jacket: "#5b5248", trousers: "#3d3a36", shirt: "#8a8278" },
  neighborB: { ...WOMAN, hair: "#3a3029", jacket: "#454a4f", trousers: "#35383b", shirt: "#7c7f80" },
};

let instance = 0;
const texCache = {};

export function createMonserrat(stage, opts) {
  const key = `monserrat-${++instance}`;
  const pending = [];
  const bg = "#0A0B0D";
  const renderer = makeRenderer(stage, bg);
  renderer.toneMappingExposure = 1.05;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(bg);
  scene.fog = new THREE.FogExp2("#0E1013", 0.05);
  const camera = new THREE.PerspectiveCamera(34, 1920 / 1080, 0.05, 200);
  const show = Object.assign({ fallen: true, neighbors: false, visitor: false }, opts.show || {});
  const cue = opts.cues || {};
  const sway = opts.sway ?? 1;

  // ---- environment: a dim room with one warm and one cold patch, for soft reflections on the PBR surfaces.
  {
    const env = new THREE.Scene();
    env.add(new THREE.Mesh(new THREE.BoxGeometry(10, 6, 14), new THREE.MeshBasicMaterial({ color: "#1a1816", side: THREE.BackSide })));
    const warmPatch = new THREE.Mesh(new THREE.SphereGeometry(0.5, 16, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color("#ffcf9a").multiplyScalar(6) }));
    warmPatch.position.set(0, 2.5, -3);
    const coldPatch = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 2.4), new THREE.MeshBasicMaterial({ color: new THREE.Color("#bcd0e8").multiplyScalar(2) }));
    coldPatch.position.set(0, 1.2, 6.9);
    coldPatch.rotation.y = Math.PI;
    env.add(warmPatch, coldPatch);
    const pm = new THREE.PMREMGenerator(renderer);
    scene.environment = pm.fromScene(env, 0.04).texture;
    scene.environmentIntensity = 0.35;
  }

  // ---- light
  scene.add(new THREE.HemisphereLight("#5d6a7a", "#1b1714", 0.18));
  const BULB_POS = new THREE.Vector3(0.15, LANDING_Y + 2.15, -3.7);
  const bulb = new THREE.PointLight("#FFC98F", 22, 12, 1.6);
  bulb.position.copy(BULB_POS);
  bulb.castShadow = true;
  bulb.shadow.mapSize.set(1024, 1024);
  bulb.shadow.bias = -0.0015;
  bulb.shadow.radius = 3;
  scene.add(bulb);
  // Fixture: cord, socket, a bare bulb.
  {
    const cord = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.006, CEIL - BULB_POS.y - 0.08, 6), new THREE.MeshStandardMaterial({ color: "#111", roughness: 0.6 }));
    cord.position.set(BULB_POS.x, (CEIL + BULB_POS.y + 0.08) / 2, BULB_POS.z);
    const socket = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.026, 0.07, 12), new THREE.MeshStandardMaterial({ color: "#2a2723", roughness: 0.5, metalness: 0.3 }));
    socket.position.set(BULB_POS.x, BULB_POS.y + 0.07, BULB_POS.z);
    const glass = new THREE.Mesh(new THREE.SphereGeometry(0.045, 16, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color("#fff1d8").multiplyScalar(3) }));
    glass.position.copy(BULB_POS);
    glass.scale.set(1, 1.25, 1);
    scene.add(cord, socket, glass);
  }
  // Cold rim from high up the stairwell (behind the landing), so figures separate from the dark walls.
  const rim = new THREE.SpotLight("#9fb3cc", 9, 14, 0.55, 0.8, 1.4);
  rim.position.set(-1.2, CEIL - 0.2, -4.6);
  rim.target.position.set(0.3, 0.6, 0.8);
  scene.add(rim, rim.target);
  const day = new THREE.SpotLight("#C9D6E6", 0, 18, 0.62, 0.55, 1.2);
  day.position.set(0, 2.1, 6.6);
  day.target.position.set(0, 0, 1.0);
  day.castShadow = true;
  day.shadow.mapSize.set(1024, 1024);
  day.shadow.bias = -0.001;
  scene.add(day, day.target);

  // ---- materials
  const loader = new THREE.TextureLoader();
  const tex = (set, map, srgb) => {
    const k = `${set}/${map}`;
    if (!texCache[k]) {
      texCache[k] = new Promise((ok, no) => loader.load(`assets/tex/${set}/${map}.jpg`, (t) => {
        t.wrapS = t.wrapT = THREE.RepeatWrapping;
        t.anisotropy = 8;
        if (srgb) t.colorSpace = THREE.SRGBColorSpace;
        ok(t);
      }, undefined, () => no(new Error(`texture ${k} failed to load`))));
    }
    return texCache[k];
  };
  // A PBR material from a Poly Haven set, tiled rx × ry, tinted. Maps are filled in when they load.
  const pbr = (set, rx, ry, tint, { normal = 0.7, rough = 1, metal = 0 } = {}) => {
    const m = new THREE.MeshStandardMaterial({ color: tint, roughness: rough, metalness: metal });
    m.normalScale.set(normal, normal);
    pending.push(Promise.all([tex(set, "diff", true), tex(set, "nor"), tex(set, "rough")]).then(([d, n, r]) => {
      for (const [slot, t] of [["map", d], ["normalMap", n], ["roughnessMap", r]]) {
        const c = t.clone();
        c.repeat.set(rx, ry);
        c.needsUpdate = true;
        m[slot] = c;
      }
      m.needsUpdate = true;
    }));
    return m;
  };
  const flat = (c, r = 0.9, extra = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: r }, extra));
  const box = (w, h, d, m, x, y, z, parent = scene) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
    b.position.set(x, y, z);
    b.castShadow = b.receiveShadow = true;
    parent.add(b);
    return b;
  };

  // ---- architecture: painted plaster walls over a dark dado, worn stone floor and treads, wooden doors and rail.
  const floorM = pbr("concrete_wall_008", 3, 6, "#8a8279", { normal: 0.5 });
  const landM = pbr("concrete_wall_008", 3, 1.4, "#8a8279", { normal: 0.5 });
  const wallM = pbr("concrete_wall_008", 4, 2.6, "#c9c0b2", { normal: 0.9 });
  const backM = pbr("concrete_wall_008", 2, 2.6, "#c9c0b2", { normal: 0.9 });
  const dadoM = pbr("concrete_wall_008", 4, 0.5, "#4a4f47", { normal: 0.6 });
  const ceilM = pbr("concrete_wall_008", 2, 4, "#6d6862", { normal: 0.4 });
  box(4.6, 0.1, 9.4, floorM, 0, -0.05, 1.4); // ground hall floor (z −3.3 … 6.1)
  box(4.6, 0.1, 2.0, landM, 0, LANDING_Y - 0.05, -3.8); // landing slab
  box(0.2, CEIL, 11, wallM, -2.3, CEIL / 2, 0.9);
  box(0.2, CEIL, 11, wallM, 2.3, CEIL / 2, 0.9);
  box(4.6, CEIL, 0.2, backM, 0, CEIL / 2, -4.9);
  box(4.6, 0.2, 11, ceilM, 0, CEIL + 0.1, 0.9);
  box(0.03, 1.15, 11, dadoM, -2.185, 0.575, 0.9); // dado on the ground floor walls
  box(0.03, 1.15, 11, dadoM, 2.185, 0.575, 0.9);
  box(0.03, 1.15, 2.0, dadoM, -2.185, LANDING_Y + 0.575, -3.85); // and on the landing
  box(0.03, 1.15, 2.0, dadoM, 2.185, LANDING_Y + 0.575, -3.85);
  box(4.2, 1.15, 0.03, dadoM, 0, LANDING_Y + 0.575, -4.785);
  const stripM = flat("#2a2723", 0.6);
  for (const [x, y, z, w, d] of [[-2.17, 1.16, 0.9, 0.04, 11], [2.17, 1.16, 0.9, 0.04, 11], [0, LANDING_Y + 1.16, -4.775, 4.2, 0.04]]) {
    box(w, 0.035, d, stripM, x, y, z); // dado rail
  }
  // Stairs: stone treads with a dark nosing.
  const treadM = pbr("concrete_wall_008", 1.2, 0.4, "#a39a8e", { normal: 0.45 });
  const nose = flat("#2c2925", 0.55);
  for (let i = 0; i < STAIR.steps; i++) {
    const y = (i + 1) * STAIR.rise;
    const z = STAIR.z0 - (i + 0.5) * STAIR.run;
    box(STAIR.width, y, STAIR.run, treadM, 0.35, y / 2, z);
    box(STAIR.width + 0.02, 0.03, 0.045, nose, 0.35, y + 0.012, z + STAIR.run / 2 - 0.02);
  }
  // Iron balusters and a wooden handrail on the open (left) side.
  const iron = flat("#141414", 0.45, { metalness: 0.5 });
  const woodM = pbr("dark_wood", 0.3, 3, "#8c7764", { normal: 0.6 });
  const railX = 0.35 - STAIR.width / 2;
  for (let i = 0; i <= STAIR.steps; i++) {
    const y = i * STAIR.rise;
    box(0.018, 0.92, 0.018, iron, railX, y + 0.46, STAIR.z0 - i * STAIR.run - 0.14);
  }
  const railLen = Math.hypot(STAIR.steps * STAIR.run, LANDING_Y);
  const rail = box(0.07, 0.05, railLen + 0.1, woodM, railX, LANDING_Y / 2 + 0.95, STAIR.z0 - (STAIR.steps * STAIR.run) / 2);
  rail.rotation.x = Math.atan2(LANDING_Y, STAIR.steps * STAIR.run);
  box(0.07, 0.05, 2.0, woodM, railX, LANDING_Y + 0.95, LANDING_Z0 - 1.0);
  for (let i = 1; i <= 5; i++) box(0.018, 0.92, 0.018, iron, railX, LANDING_Y + 0.46, LANDING_Z0 - i * 0.33);

  // Doors: street door (front, +z) and two flat doors on the landing, panelled wood with brass knobs. A glow plane
  // behind each leaf (daylight / a lit flat) shows as it swings open.
  const doorM = pbr("dark_wood", 1, 2, "#a08770", { normal: 0.8 });
  const panelM = pbr("dark_wood", 0.6, 0.9, "#7d6957", { normal: 0.8 });
  const frameM = pbr("dark_wood", 0.3, 2, "#5e4d40", { normal: 0.6 });
  const knobM = flat("#b59a6a", 0.35, { metalness: 0.8 });
  const hinged = (w, h, x, y, z, rotY) => {
    const pivot = new THREE.Group();
    pivot.position.set(x, y, z);
    pivot.rotation.y = rotY;
    scene.add(pivot);
    box(w, h, 0.05, doorM, w / 2, h / 2, 0, pivot);
    for (const [py, ph] of [[h * 0.72, h * 0.34], [h * 0.27, h * 0.34]]) {
      box(w * 0.62, ph, 0.02, panelM, w / 2, py, 0.03, pivot);
      box(w * 0.62, ph, 0.02, panelM, w / 2, py, -0.03, pivot);
    }
    const knob = new THREE.Mesh(new THREE.SphereGeometry(0.03, 14, 10), knobM);
    knob.position.set(w - 0.09, h * 0.47, 0.06);
    pivot.add(knob);
    const knob2 = knob.clone();
    knob2.position.z = -0.06;
    pivot.add(knob2);
    return pivot;
  };
  const glow = (w, h, x, y, z, rotY) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: "#000000" }));
    m.position.set(x, y, z);
    m.rotation.y = rotY;
    scene.add(m);
    return m;
  };
  // Door casings around each opening.
  const casing = (x, y, z, w, h, alongZ) => {
    const t = 0.09;
    if (alongZ) {
      box(0.04, h + t, t, frameM, x, y + (h + t) / 2, z - w / 2 - t / 2);
      box(0.04, h + t, t, frameM, x, y + (h + t) / 2, z + w / 2 + t / 2);
      box(0.04, t, w + 2 * t, frameM, x, y + h + t / 2, z);
    } else {
      box(t, h + t, 0.04, frameM, x - w / 2 - t / 2, y + (h + t) / 2, z);
      box(t, h + t, 0.04, frameM, x + w / 2 + t / 2, y + (h + t) / 2, z);
      box(w + 2 * t, t, 0.04, frameM, x, y + h + t / 2, z);
    }
  };
  // Street door: closed leaf spans x −0.6 … 0.6 at z 6.0, swings inward.
  const street = hinged(1.2, 2.3, 0.6, 0, 6.0, Math.PI);
  const streetGlow = glow(1.2, 2.3, 0, 1.15, 6.06, Math.PI);
  casing(0, 0, 5.98, 1.2, 2.3, false);
  // Landing doors, leaf 7 cm off the wall, glow plane between leaf and wall.
  const doorL = hinged(0.95, 2.15, -2.12, LANDING_Y, -3.0, Math.PI / 2); // spans z −3.0 … −3.95
  const doorR = hinged(0.95, 2.15, 2.12, LANDING_Y, -4.0, -Math.PI / 2); // spans z −4.0 … −3.05
  casing(-2.17, LANDING_Y, -3.475, 0.95, 2.15, true);
  casing(2.17, LANDING_Y, -3.525, 0.95, 2.15, true);
  const warm = [
    { plane: glow(0.95, 2.15, -2.185, LANDING_Y + 1.075, -3.475, Math.PI / 2), light: new THREE.PointLight("#FFC27A", 0, 4, 1.8) },
    { plane: glow(0.95, 2.15, 2.185, LANDING_Y + 1.075, -3.525, -Math.PI / 2), light: new THREE.PointLight("#FFC27A", 0, 4, 1.8) },
  ];
  warm[0].light.position.set(-1.7, LANDING_Y + 1.3, -3.5);
  warm[1].light.position.set(1.7, LANDING_Y + 1.3, -3.5);
  warm.forEach((w) => scene.add(w.light));

  // ---- the package (amber focus): paper parcel tied with string. Placed at the visitor's right hand each frame.
  const pkgMat = new THREE.MeshStandardMaterial({ color: "#cdb68f", roughness: 0.85, emissive: C.amber, emissiveIntensity: 0 });
  const pkg = new THREE.Group();
  {
    const parcel = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.11, 0.18), pkgMat);
    parcel.castShadow = true;
    parcel.position.y = -0.24;
    pkg.add(parcel);
    const string = flat("#6B4A2F", 0.8);
    [0, Math.PI / 2].forEach((r) => {
      const s = new THREE.Mesh(new THREE.BoxGeometry(r ? 0.27 : 0.012, 0.115, r ? 0.012 : 0.19), string);
      s.position.y = -0.24;
      pkg.add(s);
    });
    const loop = new THREE.Mesh(new THREE.TorusGeometry(0.03, 0.005, 6, 14), string);
    loop.position.y = -0.16;
    pkg.add(loop);
  }
  pkg.visible = false;
  scene.add(pkg);

  // ---- figures (loaded asynchronously, faceless, neutral poses: no invented reactions)
  const figs = {};
  const addFig = (name, pal, setup) => {
    pending.push(loadFigure(FIG, pal).then((f) => {
      poseArmsDown(f, 0.1);
      setup(f);
      saveRest(f);
      scene.add(f.root);
      figs[name] = f;
    }));
  };
  if (show.fallen) {
    addFig("fallen", PALS.fallen, (f) => {
      turn(f, "upperarm_l", [0, 0, 1], -0.35);
      turn(f, "upperarm_r", [0, 0, 1], 0.2);
      turn(f, "thigh_r", [1, 0, 0], -0.25);
      turn(f, "calf_r", [1, 0, 0], 0.4);
      turn(f, "neck_01", [0, 1, 0], 0.5);
      f.scene.rotation.x = -Math.PI / 2; // on her back, head toward the back wall
      f.root.position.set(0.05, LANDING_Y, LANDING_Z0 - 0.15);
      f.root.rotation.y = 0.5;
      settle(f, LANDING_Y);
    });
  }
  if (show.neighbors) {
    [[-1.6, -3.3, 1.35, PALS.neighborA], [1.6, -3.8, -1.45, PALS.neighborB]].forEach(([x, z, ry, pal], i) => {
      addFig(`n${i}`, pal, (f) => {
        f.root.position.set(x, LANDING_Y, z);
        f.root.rotation.y = ry;
        f.root.visible = false;
      });
    });
  }
  if (show.visitor) {
    addFig("visitor", PALS.visitor, (f) => {
      turn(f, "upperarm_r", [1, 0, 0], -0.12); // the parcel hand a little forward
      turn(f, "lowerarm_r", [1, 0, 0], -0.35);
    });
  }

  // Visitor path: [[t, x, z], ...] — walks between keys (eased), stands still between equal keys. y: floor height.
  const vo = opts.visitor || {};
  const path = vo.path || [[0, 0.35, 5.2]];
  const keys = opts.camera;
  function visitorAt(t) {
    if (t <= path[0][0]) return { x: path[0][1], z: path[0][2], moving: 0, dir: null, dist: 0 };
    let dist = 0;
    for (let i = 0; i < path.length - 1; i++) {
      const [ta, xa, za] = path[i];
      const [tb, xb, zb] = path[i + 1];
      const seg = Math.hypot(xb - xa, zb - za);
      if (t <= tb) {
        const u = clamp01((t - ta) / (tb - ta));
        const e = ease.sine(u);
        const still = seg < 1e-3;
        const speed = still ? 0 : Math.sin(Math.PI * u); // ramps in and out with the eased segment
        return { x: xa + (xb - xa) * e, z: za + (zb - za) * e, moving: Math.min(1, speed * 1.6), dir: still ? null : Math.atan2(xb - xa, zb - za), dist: dist + seg * e };
      }
      dist += seg;
    }
    const l = path[path.length - 1];
    return { x: l[1], z: l[2], moving: 0, dir: null, dist };
  }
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

  const hand = new THREE.Vector3();
  let lastT = 0;
  function render(t) {
    lastT = t;
    // Street door opens at cue.door (daylight in), closes 2.4 s later.
    const dOpen = ease.inOut(clamp01((t - (cue.door ?? 99)) / 0.8)) * (1 - ease.inOut(clamp01((t - (cue.door ?? 99) - 2.4) / 0.9)));
    street.rotation.y = Math.PI - 1.2 * dOpen;
    streetGlow.material.color.set("#07080a").lerp(new THREE.Color("#E4ECF5").multiplyScalar(1.15), dOpen);
    day.intensity = 90 * dOpen;
    // Neighbours' doors swing open at cue.doorsOpen; warm light spills onto the landing.
    const nOpen = ease.out(clamp01((t - (cue.doorsOpen ?? 99)) / 0.9));
    doorL.rotation.y = Math.PI / 2 - 1.3 * nOpen;
    doorR.rotation.y = -Math.PI / 2 - 1.3 * nOpen;
    warm.forEach((w) => {
      w.plane.material.color.set("#FFCF8E").multiplyScalar(1.4 * nOpen);
      w.light.intensity = 7 * nOpen;
    });
    [figs.n0, figs.n1].forEach((f, i) => {
      if (!f) return;
      const a = clamp01((t - (cue.doorsOpen ?? 99) - 0.5 - i * 0.3) / 0.7);
      f.root.visible = a > 0;
      const x0 = i ? 1.6 : -1.6;
      f.root.position.x = x0 + (i ? -0.25 : 0.25) * ease.out(a) + (i ? 0.3 : -0.3) * (1 - ease.out(a));
    });
    const v = figs.visitor;
    if (v) {
      const p = visitorAt(t);
      const ph = (p.dist / 0.62) * Math.PI * 2; // stride ~0.62 m per cycle: phase follows distance, feet don't slide
      v.root.position.set(p.x, (vo.y ?? 0) + 0.012 * Math.abs(Math.sin(ph)) * p.moving, p.z);
      v.root.rotation.y = p.dir ?? facingAt(t);
      restore(v);
      walk(v, ph, p.moving, { carryR: true });
      v.root.updateMatrixWorld(true);
      v.bone("hand_r").getWorldPosition(hand);
      pkg.position.copy(hand);
      pkg.rotation.set(0, v.root.rotation.y, 0.06 * Math.sin(ph) * p.moving);
      pkg.visible = true;
    }
    const g = ease.out(clamp01((t - (cue.glow ?? 99)) / 0.8));
    pkgMat.emissiveIntensity = 0.22 * g;
    // Camera: keyed shots plus a slow handheld drift (deterministic sines).
    applyCamera(camera, cameraAt(keys, t));
    if (sway) {
      const a = 0.012 * sway;
      camera.position.x += a * (Math.sin(t * 0.83) + 0.45 * Math.sin(t * 2.07 + 1.3));
      camera.position.y += a * 0.7 * (Math.sin(t * 1.11 + 0.4) + 0.4 * Math.sin(t * 2.71));
      camera.rotateZ(0.0025 * sway * Math.sin(t * 0.61 + 0.9));
    }
    renderer.render(scene, camera);
  }

  // Frames are captured only once textures and figures are in; then the current frame is redrawn.
  window.__hf = window.__hf || {};
  window.__hf.buildReady = window.__hf.buildReady || {};
  window.__hf.buildReady[key] = Promise.all(pending).then(() => render(lastT));
  return render;
}
