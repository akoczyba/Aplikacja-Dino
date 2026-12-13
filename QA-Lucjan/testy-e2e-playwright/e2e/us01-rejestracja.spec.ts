import { Page, expect, test } from '@playwright/test';
import { API, KONTO, profilApi, unikalnyEmail } from './helpers';

const HASLO = 'TestE2e-Dino2026';

async function wypelnijRejestracje(page: Page, opcje: {
  email: string; imie?: string; haslo?: string; powtorz?: string; regulamin?: boolean; rodo?: boolean;
}) {
  await page.goto('/register');
  await page.getByPlaceholder('jan@kowalski.pl').fill(opcje.email);
  await page.getByPlaceholder('Jan', { exact: true }).fill(opcje.imie ?? 'Andrzej');
  await page.getByPlaceholder('Minimum 8 znaków').fill(opcje.haslo ?? HASLO);
  await page.getByPlaceholder('••••••••').fill(opcje.powtorz ?? opcje.haslo ?? HASLO);
  if (opcje.regulamin ?? true) await page.getByLabel(/regulamin aplikacji/).check();
  if (opcje.rodo ?? true) await page.getByLabel(/prywatności RODO/).check();
  await page.getByRole('button', { name: 'Zarejestruj się' }).click();
}

test.describe('US-01 Rejestracja nowego użytkownika ze zgodami RODO', () => {
  test('TC-US01-003 poprawna rejestracja zapisuje konto ze zgodami i loguje użytkownika', async ({ page, request }) => {
    const email = unikalnyEmail();
    await wypelnijRejestracje(page, { email, imie: 'Andrzej' });

    await expect(page, 'automatyczne zalogowanie → Pulpit').toHaveURL('/');
    await expect(page.getByText('Cześć, Andrzej')).toBeVisible();
    const jwt = await page.evaluate(() => localStorage.getItem('access_token'));
    expect(jwt, 'token JWT w localStorage').toBeTruthy();

    // konto wraz ze statusem zgód zapisane w bazie danych
    const user = await profilApi(request, jwt!);
    expect(user.email).toBe(email);
    expect(user.consents.terms_accepted).toBe(true);
    expect(user.consents.privacy_policy_accepted).toBe(true);
  });

  test('TC-US01-004 zajęty adres e-mail blokuje rejestrację', async ({ page }) => {
    await wypelnijRejestracje(page, { email: KONTO.email });
    await expect(page.getByText('Konto z tym adresem e-mail już istnieje.')).toBeVisible();
    await expect(page).toHaveURL('/register');
  });

  test('TC-US01-004 różne hasła blokują rejestrację', async ({ page }) => {
    await wypelnijRejestracje(page, { email: unikalnyEmail(), powtorz: 'InneHaslo-2026' });
    await expect(page.getByText('Hasła nie są identyczne.')).toBeVisible();
    await expect(page).toHaveURL('/register');
  });

  for (const [wariant, zgody] of [
    ['A – brak akceptacji regulaminu', { regulamin: false, rodo: true }],
    ['B – brak zgody RODO', { regulamin: true, rodo: false }],
  ] as const) {
    test(`TC-US01-005 ${wariant} blokuje rejestrację`, async ({ page, request }) => {
      const email = unikalnyEmail('e2e.pw.bezzgody');
      await wypelnijRejestracje(page, { email, ...zgody });

      await expect(page.getByText('Zaakceptuj regulamin oraz politykę prywatności.')).toBeVisible();
      await expect(page).toHaveURL('/register');
      expect(await page.evaluate(() => localStorage.getItem('access_token'))).toBeNull();

      // konto nie powstało w bazie – logowanie przez API zwraca 401
      const res = await request.post(`${API}/auth/login`, { data: { email, password: HASLO } });
      expect(res.status()).toBe(401);
    });
  }
});
