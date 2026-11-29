// Pose functions: time (and a 0..1 "amount" of walking) in, bone angles out. One per kind of body.
// Angles are radians, positive = clockwise on screen. dy is in art pixels (negative = up).
const POSES = {
  // four-legged walk, diagonal pairs; cyc = steps per second
  walkQuad(t, amt = 1, cyc = 1.15, seed = 0) {
    const ph = t * cyc * Math.PI * 2 + seed, s = Math.sin, A = 0.24 * amt;
    const lift = p => [0, -9 * amt * Math.max(0, Math.cos(p))];
    return { dy: -Math.abs(s(ph)) * 16 * amt + s(t * 1.7 + seed) * 2.5 * (1 - amt),
      ang: { hindN: A * s(ph), foreF: A * 0.8 * s(ph + 0.4), hindF: A * s(ph + Math.PI), foreN: A * s(ph + Math.PI + 0.4),
             tail: 0.07 * s(ph * 0.5 + 1) * amt + 0.04 * s(t * 0.9 + seed),
             neck: 0.035 * amt * s(ph * 2 + 0.6) + 0.015 * s(t * 0.8 + seed), head: -0.04 * amt * s(ph * 2 + 1.2) + 0.02 * s(t * 0.6 + seed) },
      off: { hindN: lift(ph), foreF: lift(ph + 0.4), hindF: lift(ph + Math.PI), foreN: lift(ph + Math.PI + 0.4) },
      blink: blinkAt(t, seed) };
  },
  // two-legged walk, arms held out and bobbing a little
  walkBiped(t, amt = 1, cyc = 1.5, seed = 0) {
    const ph = t * cyc * Math.PI * 2 + seed, s = Math.sin, A = 0.30 * amt;
    const lift = p => [0, -12 * amt * Math.max(0, Math.cos(p))];
    return { dy: -Math.abs(s(ph)) * 18 * amt + s(t * 1.7 + seed) * 2.5 * (1 - amt),
      ang: { legN: A * s(ph), legF: A * s(ph + Math.PI), tail: 0.08 * s(ph + 1) * amt + 0.04 * s(t * 1.1 + seed),
             arms: 0.03 * amt * s(ph * 2) + 0.015 * s(t * 1.3 + seed), head: 0.04 * amt * s(ph * 2 + 1) + 0.02 * s(t * 0.7 + seed) },
      off: { legN: lift(ph), legF: lift(ph + Math.PI) }, blink: blinkAt(t, seed) };
  },
  // standing and breathing
  idle(t, amt = 0, cyc = 1, seed = 0) {
    const s = Math.sin;
    return { dy: s(t * 1.7 + seed) * 3,
      ang: { head: 0.03 * s(t * 0.8 + seed), neck: 0.02 * s(t * 0.6 + seed * 2), tail: 0.07 * s(t * 1.1 + seed), arms: 0.03 * s(t * 1.4 + seed), arm: 0.03 * s(t * 1.4 + seed) },
      blink: blinkAt(t, seed) };
  },
  // flapping
  fly(t, amt = 1, cyc = 2.6, seed = 0) {
    const ph = t * cyc * Math.PI * 2 + seed, s = Math.sin, f = s(ph);
    return { dy: -s(ph - 1.2) * 26 * amt,
      ang: { wingU: 0.10 + 0.36 * f * amt, wingL: -0.06 - 0.30 * f * amt, legs: 0.10 * s(ph - 1), head: 0.03 * s(ph - 0.6) },
      blink: blinkAt(t, seed) };
  },
};
