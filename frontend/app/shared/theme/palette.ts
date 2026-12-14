/**
 * Генерация фирменной палитры PrimeVue из одного бренд-цвета.
 *
 * Один и тот же helper питает два сценария:
 * - статический пресет (`TzdRentPreset`) — лендинг, логин, SSR до загрузки тенанта;
 * - рантайм-брендинг тенанта (`plugins/tenant.ts`) — white-label из `/public/tenant`.
 *
 * Шаги 50–950 строятся в OKLCH: оттенок бренда сохраняется, меняются только
 * светлота и насыщенность, поэтому палитра выглядит ровной, а не «миксом с
 * белым/чёрным». Шаг 500 — ровно исходный цвет.
 */

export const PALETTE_STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950] as const

export type PaletteStep = (typeof PALETTE_STEPS)[number]
export type BrandPalette = Record<PaletteStep, string>

/** Светлые оттенки: доля пути от бренд-цвета к белому. */
const TINT_STOPS: ReadonlyArray<readonly [PaletteStep, number]> = [
  [50, 0.95],
  [100, 0.85],
  [200, 0.7],
  [300, 0.5],
  [400, 0.25],
]

/** Тёмные оттенки: доля пути от бренд-цвета к чёрному. */
const SHADE_STOPS: ReadonlyArray<readonly [PaletteStep, number]> = [
  [600, 0.14],
  [700, 0.28],
  [800, 0.43],
  [900, 0.58],
  [950, 0.76],
]

const TINT_CHROMA_FALLOFF = 0.72
const SHADE_CHROMA_FALLOFF = 0.35

/** `surface.900` светлой части Aura — фон, на котором живут кнопки в тёмной теме. */
export const DARK_SURFACE = '#18181b'

const HEX_PATTERN = /^#?([0-9a-f]{3}|[0-9a-f]{6})$/i

type Rgb = readonly [number, number, number]

const clamp = (value: number): number => Math.min(1, Math.max(0, value))

export const normalizeHex = (value: string): string => {
  const match = HEX_PATTERN.exec(value.trim())

  if (!match) {
    throw new Error(`Некорректный цвет: "${value}"`)
  }

  const raw = match[1]!.toLowerCase()
  const full = raw.length === 3
    ? raw.split('').map(char => char + char).join('')
    : raw

  return `#${full.toUpperCase()}`
}

const hexToRgb = (hex: string): Rgb => {
  const normalized = normalizeHex(hex).slice(1)

  return [
    Number.parseInt(normalized.slice(0, 2), 16) / 255,
    Number.parseInt(normalized.slice(2, 4), 16) / 255,
    Number.parseInt(normalized.slice(4, 6), 16) / 255,
  ]
}

const rgbToHex = (rgb: Rgb): string => `#${rgb
  .map(channel => Math.round(clamp(channel) * 255).toString(16).padStart(2, '0'))
  .join('')
  .toUpperCase()}`

const srgbToLinear = (channel: number): number =>
  channel <= 0.04045 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4

const linearToSrgb = (channel: number): number => {
  const value = clamp(channel)

  return value <= 0.0031308 ? 12.92 * value : 1.055 * value ** (1 / 2.4) - 0.055
}

const rgbToOklab = ([red, green, blue]: Rgb): Rgb => {
  const r = srgbToLinear(red)
  const g = srgbToLinear(green)
  const b = srgbToLinear(blue)

  const l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
  const m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
  const s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)

  return [
    0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s,
    1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s,
    0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s,
  ]
}

const oklabToRgb = ([lightness, a, b]: Rgb): Rgb => {
  const l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
  const m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
  const s = (lightness - 0.0894841775 * a - 1.291485548 * b) ** 3

  return [
    linearToSrgb(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s),
    linearToSrgb(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s),
    linearToSrgb(-0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s),
  ]
}

const oklchToHex = (lightness: number, chroma: number, hue: number): string =>
  rgbToHex(oklabToRgb([lightness, chroma * Math.cos(hue), chroma * Math.sin(hue)]))

/**
 * Палитра 50–950 для бренд-цвета. Исключение — некорректный hex.
 */
export const brandPalette = (primary: string): BrandPalette => {
  const normalized = normalizeHex(primary)
  const [lightness, a, b] = rgbToOklab(hexToRgb(normalized))
  const chroma = Math.hypot(a, b)
  const hue = Math.atan2(b, a)

  const palette: Partial<BrandPalette> = { 500: normalized }

  for (const [step, weight] of TINT_STOPS) {
    palette[step] = oklchToHex(
      lightness + (1 - lightness) * weight,
      chroma * (1 - TINT_CHROMA_FALLOFF * weight),
      hue,
    )
  }

  for (const [step, weight] of SHADE_STOPS) {
    palette[step] = oklchToHex(
      lightness * (1 - weight),
      chroma * (1 - SHADE_CHROMA_FALLOFF * weight),
      hue,
    )
  }

  return palette as BrandPalette
}

const relativeLuminance = (color: string): number => {
  const [red, green, blue] = hexToRgb(color)

  return 0.2126 * srgbToLinear(red) + 0.7152 * srgbToLinear(green) + 0.0722 * srgbToLinear(blue)
}

/** Контраст пары цветов по WCAG 2.x (1…21). */
export const contrastRatio = (foreground: string, background: string): number => {
  const lighter = Math.max(relativeLuminance(foreground), relativeLuminance(background))
  const darker = Math.min(relativeLuminance(foreground), relativeLuminance(background))

  return (lighter + 0.05) / (darker + 0.05)
}

/** Самый читаемый из кандидатов на фоне `background` (AA ≥ 4.5 — на совести вызова). */
const readableOn = (background: string, candidates: readonly string[]): string =>
  candidates.reduce((best, candidate) =>
    contrastRatio(candidate, background) > contrastRatio(best, background) ? candidate : best,
  )

/**
 * CSS-переменные PrimeVue для бренд-цвета тенанта.
 *
 * Отдаём не только `--p-primary-color`, но и всю шкалу `--p-primary-50…950`:
 * подсветка меню, градиенты карточек и фокус-ринги Aura ссылаются на неё, и без
 * шкалы интерфейс остаётся зелёным Nuxt-цветом.
 *
 * Селекторы умышленно задвоены (`:root:root`): PrimeVue печатает свою тему в
 * `:root, :host` и подключает её после наших тегов, поэтому при равной
 * специфичности побеждал бы emerald-пресет. `:root.app-dark` в тёмной теме
 * должен перебивать светлый блок — он идёт с той же повышенной специфичностью.
 */
export const brandCssVars = (primary: string): string => {
  const palette = brandPalette(primary)
  const paletteVars = PALETTE_STEPS.map(step => `--p-primary-${step}:${palette[step]};`).join('')

  const lightContrast = readableOn(palette[500], ['#000000', '#FFFFFF'])
  const darkContrast = readableOn(palette[400], [DARK_SURFACE, '#FFFFFF'])
  const darkContrastVar = darkContrast === DARK_SURFACE ? 'var(--p-surface-900)' : darkContrast

  return [
    `:root:root{${paletteVars}`,
    `--p-primary-color:${palette[500]};`,
    `--p-primary-contrast-color:${lightContrast};`,
    `--p-primary-hover-color:${palette[600]};`,
    `--p-primary-active-color:${palette[700]};}`,
    `:root:root.app-dark{--p-primary-color:${palette[400]};`,
    `--p-primary-contrast-color:${darkContrastVar};`,
    `--p-primary-hover-color:${palette[300]};`,
    `--p-primary-active-color:${palette[200]};}`,
  ].join('')
}
