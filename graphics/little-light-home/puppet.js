// Puppet: one flat drawing bent by soft "bones" in a WebGL shader (see rig.py for the data).
// pose = { ang: {bone: radians}, off: {bone: [dx, dy]}, blink: 0..1 }.  Positive angle = clockwise on screen.
const PUPPETS = {};
class Puppet {
  constructor(name) {
    const r = this.rig = window.RIGS[name]; this.name = name;
    const c = this.cv = document.createElement('canvas'); c.width = r.w; c.height = r.h;
    const gl = this.gl = c.getContext('webgl', { premultipliedAlpha: true, preserveDrawingBuffer: true, antialias: false });
    const N = this.N = r.weights.length * 3;
    const vs = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
    const fs = `precision highp float;
      uniform sampler2D img, img2; uniform sampler2D w0, w1, w2; uniform vec2 size; uniform float blink; uniform vec3 tint; uniform float q;
      uniform vec2 piv[${N}]; uniform vec2 off[${N}]; uniform vec2 cs[${N}];
      float wt(int i, vec2 uv){ vec3 a = texture2D(w0, uv).rgb; ${N > 3 ? 'vec3 b = texture2D(w1, uv).rgb;' : ''} ${N > 6 ? 'vec3 c = texture2D(w2, uv).rgb;' : ''}
        if(i==0) return a.r; if(i==1) return a.g; if(i==2) return a.b;
        ${N > 3 ? 'if(i==3) return b.r; if(i==4) return b.g; if(i==5) return b.b;' : ''}
        ${N > 6 ? 'if(i==6) return c.r; if(i==7) return c.g; if(i==8) return c.b;' : ''} return 0.; }
      vec2 disp(vec2 s){ vec2 d = vec2(0.); vec2 uv = s / size;
        for(int i=0;i<${N};i++){ float w = wt(i, uv); vec2 r = s - piv[i];
          vec2 q = vec2(cs[i].x*r.x - cs[i].y*r.y, cs[i].y*r.x + cs[i].x*r.y) + piv[i] + off[i]; d += w * (q - s); }
        return d; }
      void main(){ vec2 p = vec2(gl_FragCoord.x / q, size.y - gl_FragCoord.y / q); vec2 s = p;
        for(int k=0;k<4;k++) s = p - disp(s);
        vec2 uv = s / size; vec4 c = mix(texture2D(img, uv), texture2D(img2, uv), blink);
        if(uv.x<0.||uv.y<0.||uv.x>1.||uv.y>1.) c = vec4(0.);
        c.rgb *= tint;
        gl_FragColor = c; }`;
    const sh = (t, src) => { const s = gl.createShader(t); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    const pr = this.pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    gl.uniform2f(gl.getUniformLocation(pr, 'size'), r.w, r.h);
    const piv = new Float32Array(N * 2); r.bones.forEach((b, i) => { piv[i * 2] = b.pivot[0]; piv[i * 2 + 1] = b.pivot[1]; });
    gl.uniform2fv(gl.getUniformLocation(pr, 'piv'), piv);
    const srcs = [['img', r.img, true], ['img2', r.closed, true], ...r.weights.map((w, i) => ['w' + i, w, false])];
    this.ready = Promise.all(srcs.map(([u, src, pm], unit) => new Promise(res => {
      const im = new Image(); im.onload = () => {
        gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
        gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, pm);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
        for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
        gl.uniform1i(gl.getUniformLocation(pr, u), unit); res();
      }; im.src = src; })));
  }
  render(pose = {}, q = 1) {
    const { gl, pr, N, rig } = this, cw = Math.max(8, Math.round(rig.w * q)), ch = Math.max(8, Math.round(rig.h * q));
    if (this.cv.width !== cw || this.cv.height !== ch) { this.cv.width = cw; this.cv.height = ch; }
    gl.uniform1f(gl.getUniformLocation(pr, 'q'), cw / rig.w);
    const cs = new Float32Array(N * 2), off = new Float32Array(N * 2);
    for (let i = 0; i < N; i++) { cs[i * 2] = 1; }
    rig.bones.forEach((b, i) => { const a = (pose.ang && pose.ang[b.name]) || 0, o = (pose.off && pose.off[b.name]) || [0, 0];
      cs[i * 2] = Math.cos(a); cs[i * 2 + 1] = Math.sin(a); off[i * 2] = o[0]; off[i * 2 + 1] = o[1]; });
    gl.uniform2fv(gl.getUniformLocation(pr, 'cs'), cs); gl.uniform2fv(gl.getUniformLocation(pr, 'off'), off);
    gl.uniform1f(gl.getUniformLocation(pr, 'blink'), pose.blink || 0);
    gl.uniform3fv(gl.getUniformLocation(pr, 'tint'), pose.tint || [1, 1, 1]);
    gl.viewport(0, 0, cw, ch); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    return this.cv;
  }
  // feet land on (x, y); height = how tall the drawn character is, in the caller's units
  draw(ctx, x, y, height, pose = {}, { flip = false, rot = 0, alpha = 1 } = {}) {
    const r = this.rig, k = height / r.art[1];
    // draw the puppet only as large as it will appear on screen (quantised so the canvas is not resized every frame)
    const need = Math.abs(ctx.getTransform().a) * k * 1.15, q = Math.min(1, Math.ceil(need * 8) / 8), c = this.render(pose, q);
    ctx.save(); ctx.translate(x, y); if (flip) ctx.scale(-1, 1); ctx.rotate(rot); ctx.scale(k, k); ctx.globalAlpha *= alpha;
    ctx.imageSmoothingQuality = 'high'; ctx.drawImage(c, -r.feet[0], -r.feet[1], r.w, r.h); ctx.restore();
  }
}
function puppet(name) { return PUPPETS[name] || (PUPPETS[name] = new Puppet(name)); }
// natural blink: closed for ~0.12 s every few seconds, timing differs per seed
function blinkAt(t, seed = 0) { const p = 3.1 + (seed % 5) * 0.37, u = ((t + seed * 1.7) % p) / p * p; return u < 0.14 ? 1 : (u > 0.9 && u < 1.0 && seed % 2 ? 1 : 0); }
