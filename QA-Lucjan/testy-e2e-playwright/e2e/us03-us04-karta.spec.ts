import { expect, test } from '@playwright/test';
import { apiToken, bug, profilApi, token, zalogujIPrzejdz } from './helpers';

test.describe('US-03 Wirtualna DinoKarta (EAN13)', () => {
  test('TC-US03-002 Karta pokazuje kod EAN13, numer karty i punkty z API', async ({ page, request }) => {
    bug('BUG-E2E-01');
    const user = await profilApi(request, await apiToken(request));
    const { card_number, points_balance } = user.loyalty_card;

    await zalogujIPrzejdz(page, '/karta');
    await expect(page.getByLabel(`Kod kreskowy karty ${card_number}`), `kod EAN13 karty ${card_number}`).toBeVisible();
    await expect(page.getByText('EAN13').first()).toBeVisible();
    await expect(page.getByText(`${points_balance} pkt`, { exact: true })).toBeVisible();
  });

  test('TC-US03-003 Karta niedostępna bez logowania', async ({ page }) => {
    bug('BUG-E2E-04');
    await page.goto('/karta');
    await expect(page, 'przekierowanie do logowania').toHaveURL('/login');
  });
});

test.describe('US-04 Naliczanie punktów w trybie demo', () => {
  test('TC-US04-002 „Demo: +50 pkt” zapisuje saldo w bazie i pokazuje je na Karcie i w Profilu', async ({ page, request }) => {
    bug('BUG-E2E-02', 'BUG-E2E-03');
    await zalogujIPrzejdz(page, '/karta');
    const jwt = (await token(page))!;
    const przed = (await profilApi(request, jwt)).loyalty_card.points_balance as number;

    await page.getByRole('button', { name: 'Demo: +50 pkt' }).click();

    await expect
      .poll(async () => (await profilApi(request, jwt)).loyalty_card.points_balance, { message: 'saldo w bazie +50' })
      .toBe(przed + 50);
    await expect(page.getByText(`${przed + 50} pkt`, { exact: true }), 'saldo na Karcie').toBeVisible();

    await page.goto('/profil');
    await expect(page.getByText(`${przed + 50} pkt`, { exact: true }), 'saldo w Profilu').toBeVisible();
  });
});
