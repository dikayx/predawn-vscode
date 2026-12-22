// Fails if a theme has an invalid color or text that is hard to read.
import { readFileSync } from 'node:fs';

const luminance = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => {
    const c = parseInt(hex.slice(i, i + 2), 16) / 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const contrast = (a, b) => {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
};

const errors = [];
for (const kind of ['dark', 'light']) {
  const theme = JSON.parse(readFileSync(new URL(`../themes/predawn-${kind}-color-theme.json`, import.meta.url)));
  for (const [key, value] of Object.entries(theme.colors)) {
    if (!/^#([0-9a-f]{6}|[0-9a-f]{8})$/i.test(value)) errors.push(`${kind}: ${key} = ${value}`);
  }
  const background = theme.colors['editor.background'];
  for (const { scope, settings } of theme.tokenColors) {
    if (!settings.foreground) continue;
    const ratio = contrast(settings.foreground, background);
    if (ratio < 4) errors.push(`${kind}: ${scope[0]} contrast ${ratio.toFixed(2)} is below 4`);
  }
}
if (errors.length) {
  console.error(errors.join('\n'));
  process.exit(1);
}
console.log('Themes OK');
