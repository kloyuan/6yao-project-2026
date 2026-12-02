// 把思源宋体从 node_modules 复制到 public/fonts，避免访问 Google Fonts（大陆常被屏蔽）。
// CSS 按 unicode-range 分片，浏览器只下载页面实际用到的字。
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const src = join(root, 'node_modules/@fontsource/noto-serif-sc')
const out = join(root, 'public/fonts')

rmSync(out, { recursive: true, force: true })
mkdirSync(join(out, 'files'), { recursive: true })

let css = ''
for (const weight of [200, 300, 400]) {
  // 只保留 woff2
  const sheet = readFileSync(join(src, `${weight}.css`), 'utf8')
    .replace(/,\s*url\([^)]*\.woff\)\s*format\(['"]woff['"]\)/g, '')
  for (const [, file] of sheet.matchAll(/url\(\.\/files\/([^)]+)\)/g)) {
    cpSync(join(src, 'files', file), join(out, 'files', file))
  }
  css += sheet
}
writeFileSync(join(out, 'noto-serif-sc.css'), css)
