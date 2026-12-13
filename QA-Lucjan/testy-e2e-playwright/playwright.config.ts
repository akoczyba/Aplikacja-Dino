import { defineConfig, devices } from '@playwright/test';

// Wymaga uruchomionego backendu (http://localhost:8000) z danymi z backend-Dino/seed.py
// oraz frontendu (http://localhost:3000) – patrz README.md.
export default defineConfig({
  testDir: './e2e',
  timeout: 30_000,
  expect: { timeout: 5_000 },
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [['list'], ['html', { open: 'never', outputFolder: 'playwright-report' }]],
  use: {
    baseURL: process.env.FRONTEND_URL ?? 'http://localhost:3000',
    locale: 'pl-PL',
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },
  projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'] } }],
});
