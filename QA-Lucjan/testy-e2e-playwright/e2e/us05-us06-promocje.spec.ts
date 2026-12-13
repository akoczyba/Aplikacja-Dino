import { expect, test } from '@playwright/test';
import { apiGet, bug } from './helpers';

const cena = (v: string) => new RegExp(Number(v).toFixed(2).replace('.', '[,.]'));

test.describe('US-05 Przeglądanie aktualnej gazetki promocyjnej', () => {
  test('TC-US05-005 gazetka: kolejne strony, data obowiązywania i nawigacja', async ({ page, request }) => {
    bug('BUG-E2E-08');
    const gazetka = await apiGet(request, '/leaflet/current');

    await page.goto('/');
    const link = page.getByRole('link', { name: /gazetk/i });
    await expect(link, 'sekcja gazetki w menu').toBeVisible();
    await link.click();

    await expect(page.getByText(gazetka.title)).toBeVisible();
    const [r, m, d] = (gazetka.valid_to as string).split('-');
    await expect(page.getByText(new RegExp(`${d}\\.${m}\\.${r}|${gazetka.valid_to}`)), 'data obowiązywania').toBeVisible();
    await page.getByRole('button', { name: /następna|dalej|›|→/i }).click();
    await expect(page.getByText(/strona 2/i)).toBeVisible();
  });
});

test.describe('US-06 Katalog promocji z filtrowaniem kategorii', () => {
  test('TC-US06-009 wybór kategorii „Nabiał” filtruje kafelki z ceną i rabatem', async ({ page, request }) => {
    bug('BUG-E2E-09');
    const wszystkie = await apiGet(request, '/promotions');
    const nabial = wszystkie.filter((p: any) => p.category === 'Nabiał');
    const inne = wszystkie.filter((p: any) => p.category !== 'Nabiał');
    expect(nabial.length, 'dane testowe z seed.py').toBeGreaterThan(0);

    await page.goto('/');
    const filtr = page.getByRole('button', { name: 'Nabiał' }).or(page.getByRole('tab', { name: 'Nabiał' }));
    await expect(filtr, 'wybór kategorii na Pulpicie').toBeVisible();
    await filtr.click();

    for (const p of nabial) {
      const kafelek = page.locator('article, li, div').filter({ has: page.getByText(p.title, { exact: true }) }).last();
      await expect(kafelek).toBeVisible();
      await expect(kafelek.getByText(cena(p.promo_price)).first(), `cena promocyjna ${p.title}`).toBeVisible();
      if (p.discount_label) await expect(kafelek.getByText(p.discount_label), `rabat ${p.title}`).toBeVisible();
    }
    for (const p of inne) await expect(page.getByText(p.title, { exact: true })).toHaveCount(0);
  });
});
