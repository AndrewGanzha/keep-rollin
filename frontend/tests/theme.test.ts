import { describe, expect, it } from 'vitest'
import {
  brandCssVars,
  brandPalette,
  contrastRatio,
  normalizeHex,
  PALETTE_STEPS,
} from '../app/shared/theme/palette'

const BRAND_COLOR = '#00AEEF'
const DARK_SURFACE = '#18181b'

describe('normalizeHex', () => {
  it('uppercases full hex', () => {
    expect(normalizeHex('#00aeef')).toBe(BRAND_COLOR)
  })

  it('expands short hex', () => {
    expect(normalizeHex('#0af')).toBe('#00AAFF')
  })

  it('rejects garbage', () => {
    expect(() => normalizeHex('blue')).toThrow()
    expect(() => normalizeHex('#12345')).toThrow()
  })
})

describe('brandPalette', () => {
  const palette = brandPalette(BRAND_COLOR)

  it('covers 50–950 and keeps the brand color on 500', () => {
    expect(Object.keys(palette)).toHaveLength(PALETTE_STEPS.length)
    expect(palette[500]).toBe(BRAND_COLOR)
  })

  it('darkens monotonically from 50 to 950', () => {
    const contrastToWhite = PALETTE_STEPS.map(step => contrastRatio(palette[step], '#FFFFFF'))

    for (let index = 1; index < contrastToWhite.length; index += 1) {
      expect(contrastToWhite[index]).toBeGreaterThan(contrastToWhite[index - 1]!)
    }
  })

  it('keeps button text readable in both color schemes', () => {
    expect(contrastRatio('#000000', palette[500])).toBeGreaterThanOrEqual(4.5)
    expect(contrastRatio(DARK_SURFACE, palette[400])).toBeGreaterThanOrEqual(4.5)
  })
})

describe('brandCssVars', () => {
  const palette = brandPalette(BRAND_COLOR)
  const css = brandCssVars(BRAND_COLOR)

  it('overrides the whole PrimeVue primary scale, not just one token', () => {
    for (const step of PALETTE_STEPS) {
      expect(css).toContain(`--p-primary-${step}:${palette[step]}`)
    }
  })

  it('keeps light and dark semantics apart', () => {
    expect(css).toContain(':root:root{')
    expect(css).toContain(':root:root.app-dark{')
    expect(css).toContain(`--p-primary-color:${palette[500]}`)
    expect(css).toContain(`--p-primary-color:${palette[400]}`)
  })
})
