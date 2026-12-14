/**
 * Бренд тенанта, на котором крутится демо-стенд (заказчик — TZD RENT).
 *
 * Значения — единственный источник правды: их используют PrimeVue-пресет,
 * мок `/public/tenant` и компонент логотипа.
 */
export const BRAND = {
  name: 'TZD Rent',
  primaryColor: '#00AEEF',
  logoOnLight: '/brand/tzd-rent-logo-on-light.png',
  logoOnDark: '/brand/tzd-rent-logo-on-dark.png',
} as const
