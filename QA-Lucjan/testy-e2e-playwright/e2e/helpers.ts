import { APIRequestContext, Page, expect, test } from '@playwright/test';

export const API = process.env.API_URL ?? 'http://localhost:8000';

/** Konto testowe utworzone w TC-US01-003 (dane testowe, nie dane osobowe). */
export const KONTO = {
  email: 'e2e.marcin.01@dino-test.pl',
  haslo: 'TestE2e-Dino2026',
  imie: 'Marcin',
};

/** Przypisuje test do zgłoszenia błędu – widoczne w raporcie HTML. */
export function bug(...ids: string[]) {
  for (const id of ids) test.info().annotations.push({ type: 'bug', description: id });
}

export const unikalnyEmail = (prefix = 'e2e.pw') => `${prefix}.${Date.now()}@dino-test.pl`;

export async function zaloguj(page: Page, email = KONTO.email, haslo = KONTO.haslo) {
  await page.goto('/login');
  await page.getByPlaceholder('admin@example.com').fill(email);
  await page.getByPlaceholder('••••••••').fill(haslo);
  await page.getByRole('button', { name: 'Zaloguj się' }).click();
}

/** Loguje przez UI i czeka na przekierowanie na Pulpit. */
export async function zalogujIPrzejdz(page: Page, sciezka = '/') {
  await zaloguj(page);
  await expect(page).toHaveURL('/');
  if (sciezka !== '/') await page.goto(sciezka);
}

export const token = (page: Page) => page.evaluate(() => localStorage.getItem('access_token'));

export async function apiToken(request: APIRequestContext, email = KONTO.email, haslo = KONTO.haslo) {
  const res = await request.post(`${API}/auth/login`, { data: { email, password: haslo } });
  expect(res.status(), 'logowanie przez API').toBe(200);
  return (await res.json()).data.token.access_token as string;
}

/** GET do API z tokenem – sprawdzenie stanu w bazie danych. */
export async function apiGet(request: APIRequestContext, sciezka: string, jwt?: string) {
  const res = await request.get(`${API}${sciezka}`, {
    headers: jwt ? { Authorization: `Bearer ${jwt}` } : {},
  });
  expect(res.ok(), `GET ${sciezka} → ${res.status()}`).toBeTruthy();
  return (await res.json()).data;
}

export async function profilApi(request: APIRequestContext, jwt: string) {
  const data = await apiGet(request, '/users/me', jwt);
  return data.user ?? data;
}
