/* ASCII icons: draw a simple shape off-screen, sample it into characters */
window.ASCIICON = function (kind, cols, rows) {
  var W = cols * 4, H = rows * 8, c = document.createElement('canvas'); c.width = W; c.height = H;
  var g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.fillStyle = '#fff'; g.strokeStyle = '#fff';
  var cx = W / 2, cy = H / 2, s = Math.min(W, H);
  g.lineWidth = s * 0.07; g.lineCap = 'round';
  if (kind === 'ads') { // an ad card: frame, image block, headline bars, button
    g.strokeRect(cx - s * .32, cy - s * .4, s * .64, s * .8);
    g.beginPath(); g.arc(cx, cy - s * .13, s * .16, 0, 7); g.fill();
    g.fillRect(cx - s * .22, cy + s * .1, s * .44, s * .05); g.fillRect(cx - s * .22, cy + s * .19, s * .3, s * .05);
    g.fillRect(cx - s * .22, cy + s * .28, s * .2, s * .06);
  } else if (kind === 'seo') { // magnifier over rising bars
    for (var i = 0; i < 4; i++) g.fillRect(cx - s * .38 + i * s * .12, cy + s * .3 - (i + 1) * s * .12, s * .08, (i + 1) * s * .12);
    g.beginPath(); g.arc(cx + s * .1, cy - s * .08, s * .2, 0, 7); g.stroke();
    g.beginPath(); g.moveTo(cx + s * .25, cy + s * .07); g.lineTo(cx + s * .4, cy + s * .25); g.stroke();
  } else if (kind === 'agent') { // ring with nodes
    g.beginPath(); g.arc(cx, cy, s * .3, 0, 7); g.stroke();
    for (var k = 0; k < 6; k++) { var a = k / 6 * 6.283; g.beginPath(); g.arc(cx + Math.cos(a) * s * .3, cy + Math.sin(a) * s * .3, s * .06, 0, 7); g.fill(); }
    g.beginPath(); g.arc(cx, cy, s * .1, 0, 7); g.fill();
  } else if (kind === 'train') { // three heads, middle one bigger (teacher)
    [[-.25, .06, .1], [.25, .06, .1], [0, -.02, .14]].forEach(function (h) {
      g.beginPath(); g.arc(cx + h[0] * s, cy + h[1] * s - s * .1, h[2] * s, 0, 7); g.fill();
      g.beginPath(); g.ellipse(cx + h[0] * s, cy + h[1] * s + h[2] * s * 1.6, h[2] * s * 1.5, h[2] * s * 1.1, 0, 3.14, 6.283); g.fill();
    });
  }
  var d = g.getImageData(0, 0, W, H).data, R = ' .:=+*x#%@', out = [];
  for (var r = 0; r < rows; r++) { var line = ''; for (var q = 0; q < cols; q++) {
    var sum = 0; for (var yy = 0; yy < 8; yy++) for (var xx = 0; xx < 4; xx++) sum += d[((r * 8 + yy) * W + q * 4 + xx) * 4];
    line += R[Math.min(9, Math.round(sum / 32 / 255 * 9))]; } out.push(line); }
  return out;
};
