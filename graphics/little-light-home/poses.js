// Pose functions: time (and a 0..1 "amount") in, bone angles out. One per kind of body.
const POSES = {
  // four-legged walk, diagonal pairs; cyc = steps per second
  walkQuad(t, amt = 1, cyc = 1.15, seed = 0) {
    const ph = t * cyc * Math.PI * 2, s = Math.sin, A = 0.24 * amt;
    const lift = p => [0, -9 * amt * Math.max(0, Math.cos(p))];
    return { dy: -Math.abs(s(ph)) * 7 * amt + s(t * 1.7) * 1.2 * (1 - amt),
      ang: { hindN: A * s(ph), foreF: A * 0.8 * s(ph + 0.4), hindF: A * s(ph + Math.PI), foreN: A * s(ph + Math.PI + 0.4),
             tail: 0.07 * s(ph * 0.5 + 1) + 0.03 * s(t * 0.9), neck: 0.035 * amt * s(ph * 2 + 0.6) + 0.015 * s(t * 0.8 + seed), head: -0.05 * amt * s(ph * 2 + 1.2) + 0.02 * s(t * 0.6 + seed) },
      off: { hindN: lift(ph), foreF: lift(ph + 0.4), hindF: lift(ph + Math.PI), foreN: lift(ph + Math.PI + 0.4) },
      blink: blinkAt(t, seed) };
  },
};
