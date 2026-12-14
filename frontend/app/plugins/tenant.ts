import { fetchTenant, useTenant } from '~/entities/tenant'
import { useApi } from '~/shared/api'
import { brandCssVars } from '~/shared/theme'

export default defineNuxtPlugin(async () => {
  const tenant = useTenant()

  // Один style-тег на тенанта: полная шкала `--p-primary-50…950` плюс
  // семантика для светлой и тёмной темы (см. `shared/theme/palette.ts`).
  useHead(() => ({
    style: tenant.value
      ? [{ id: 'tenant-brand', textContent: brandCssVars(tenant.value.primary_color) }]
      : [],
  }))

  try {
    tenant.value = await fetchTenant(useApi())
  } catch {
    tenant.value = null
  }
})
