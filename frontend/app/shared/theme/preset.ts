import Aura from '@primevue/themes/aura'
import { definePreset } from '@primevue/themes'
import { BRAND } from './brand'
import { brandPalette, contrastRatio, DARK_SURFACE } from './palette'

const palette = brandPalette(BRAND.primaryColor)

/** Текст на бренд-фоне: для #00AEEF это чёрный (8.3:1), белый даёт только 2.5:1. */
const lightContrast = contrastRatio('#000000', palette[500]) >= contrastRatio('#FFFFFF', palette[500])
  ? '#000000'
  : '#FFFFFF'

/** В тёмной теме кнопка красится в primary.400 — фон тёмный, текст светлый. */
const darkContrast = contrastRatio(DARK_SURFACE, palette[400]) >= contrastRatio('#FFFFFF', palette[400])
  ? '{surface.900}'
  : '#FFFFFF'

/**
 * Фирменный пресет: Aura + шкала TZD RENT вместо emerald/Nuxt-зелёного.
 *
 * Пресет нужен для SSR и страниц без тенанта (лендинг, логин, 404): до того как
 * `/public/tenant` отдаст brand-цвет, интерфейс уже окрашен правильно.
 */
export const TzdRentPreset = definePreset(Aura, {
  semantic: {
    primary: palette,
    colorScheme: {
      light: { primary: { contrastColor: lightContrast } },
      dark: { primary: { contrastColor: darkContrast } },
    },
  },
})
