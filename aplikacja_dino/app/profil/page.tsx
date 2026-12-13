'use client';

import { useCallback, useEffect, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { usePathname } from 'next/navigation';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

interface Consents {
  terms_accepted: boolean;
  privacy_policy_accepted: boolean;
  marketing_push: boolean;
  marketing_sms: boolean;
}

interface LoyaltyCard {
  card_number: string;
  points_balance: number;
  barcode_format: string;
}

interface UserProfile {
  id: string;
  email: string;
  first_name: string | null;
  phone_number: string | null;
  loyalty_card: LoyaltyCard;
  consents: Consents;
}

const DEFAULT_DEMO_USER: UserProfile = {
  id: '11111111-1111-4111-8111-111111111111',
  email: 'test@email.pl',
  first_name: 'Jan',
  phone_number: '+48500600700',
  loyalty_card: {
    card_number: '2901234567890',
    points_balance: 120,
    barcode_format: 'EAN13',
  },
  consents: {
    terms_accepted: true,
    privacy_policy_accepted: true,
    marketing_push: true,
    marketing_sms: false,
  },
};

const DEMO_POINTS_AMOUNT = 50;

export default function CardPage() {
  const pathname = usePathname();
  const [user, setUser] = useState<UserProfile>(DEFAULT_DEMO_USER);
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [addingPoints, setAddingPoints] = useState(false);
  const [savingConsent, setSavingConsent] = useState<'marketing_push' | 'marketing_sms' | null>(null);
  const [feedback, setFeedback] = useState<string | null>(null);

  const getToken = () =>
    typeof window !== 'undefined'
      ? localStorage.getItem('access_token') || localStorage.getItem('token')
      : null;

  const syncUserIfPossible = useCallback(async () => {
    const token = getToken();
    if (!token) {
      setIsLoggedIn(false);
      return;
    }

    try {
      const response = await fetch('${API_URL}/users/me', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (response.ok) {
        const result = await response.json();
        if (result.success && result.data?.loyalty_card) {
          setUser({
            ...DEFAULT_DEMO_USER,
            ...result.data,
            loyalty_card: {
              ...DEFAULT_DEMO_USER.loyalty_card,
              ...result.data.loyalty_card,
            },
            consents: {
              ...DEFAULT_DEMO_USER.consents,
              ...(result.data.consents ?? {}),
            },
          });
          setIsLoggedIn(true);
        }
      }
    } catch {
      // Pozostajemy przy domyślnych danych demo
    }
  }, []);

  useEffect(() => {
    syncUserIfPossible();
  }, [syncUserIfPossible]);

  const handleDemoAddPoints = async () => {
    setAddingPoints(true);
    setFeedback(null);

    const token = getToken();
    if (token) {
      try {
        const response = await fetch('/users/me/loyalty/demo-points', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ points: DEMO_POINTS_AMOUNT }),
        });

        if (response.ok) {
          const result = await response.json();
          const updatedBalance =
            result.data?.loyalty_card?.points_balance ??
            result.data?.user?.loyalty_card?.points_balance;

          if (typeof updatedBalance === 'number') {
            setUser((prev) => ({
              ...prev,
              loyalty_card: {
                ...prev.loyalty_card,
                points_balance: updatedBalance,
              },
            }));
            setFeedback(`Naliczono +${DEMO_POINTS_AMOUNT} pkt w trybie demo.`);
            setAddingPoints(false);
            return;
          }
        }
      } catch {
        // Fallback lokalny
      }
    }

    setUser((prev) => ({
      ...prev,
      loyalty_card: {
        ...prev.loyalty_card,
        points_balance: prev.loyalty_card.points_balance + DEMO_POINTS_AMOUNT,
      },
    }));
    setFeedback(`Naliczono +${DEMO_POINTS_AMOUNT} pkt w trybie demo (lokalnie).`);
    setAddingPoints(false);
  };

  const handleToggleConsent = async (key: 'marketing_push' | 'marketing_sms') => {
    const nextValue = !user.consents[key];
    setSavingConsent(key);
    setFeedback(null);

    const token = getToken();
    if (token) {
      try {
        const response = await fetch('/users/me/consents', {
          method: 'PATCH',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ [key]: nextValue }),
        });

        if (response.ok) {
          const result = await response.json();
          setUser((prev) => ({
            ...prev,
            consents: {
              ...prev.consents,
              ...(result.data ?? { [key]: nextValue }),
            },
          }));
          setFeedback('Zaktualizowano ustawienia powiadomień.');
          setSavingConsent(null);
          return;
        }
      } catch {
        // Fallback lokalny
      }
    }

    setUser((prev) => ({
      ...prev,
      consents: {
        ...prev.consents,
        [key]: nextValue,
      },
    }));
    setFeedback('Zaktualizowano ustawienia powiadomień (lokalnie).');
    setSavingConsent(null);
  };

  const handleLogout = () => {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('access_token');
      localStorage.removeItem('token');
    }
    setIsLoggedIn(false);
    setUser(DEFAULT_DEMO_USER);
    setFeedback('Wylogowano. Wyświetlane są dane podglądowe trybu demo.');
  };

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900">
      {/* Pasek górny */}
      <header className="fixed top-0 left-0 right-0 z-50 flex h-16 items-center justify-between border-b border-gray-200 bg-white px-6 shadow-sm">
        <div className="flex items-center gap-3">
          <Image
            src="/logo.png"
            alt="Logo aplikacji"
            width={120}
            height={36}
            style={{ width: 'auto', height: 'auto' }}
            className="object-contain"
          />
        </div>

        <Link
          href="/login"
          className="rounded-lg bg-red-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-red-700"
        >
          Logowanie
        </Link>
      </header>

      {/* Pasek boczny po lewej stronie */}
      <aside className="fixed top-16 left-0 bottom-0 z-40 w-64 border-r border-gray-200 bg-white p-4">
        <nav className="flex flex-col space-y-2">
          <Link
            href="/"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Pulpit
          </Link>

          <Link
            href="/lista"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Lista Zakupów
          </Link>

          <Link
            href="/karta"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Karta
          </Link>

          <Link
            href="/kupony"
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Kupony
          </Link>

          <Link
            href="/profil"
            className="rounded-lg bg-red-500 px-4 py-2.5 text-sm font-medium text-white transition-colors"
          >
            Profil
          </Link>
        </nav>
      </aside>

      {/* Główna treść strony */}
      <main className="pt-16 pl-64">
        <div className="max-w-3xl p-8">
          <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">Profil</h1>
            </div>

            <button
              type="button"
              onClick={handleLogout}
              className="rounded-lg border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-800 transition-colors hover:bg-gray-100"
            >
              Wyloguj
            </button>
          </div>

          <div className="space-y-6">
            {/* Dane konta i punkty lojalnościowe */}
            <section className="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
              <div className="mb-6 flex flex-wrap items-start justify-between gap-4 border-b border-gray-100 pb-4">
                <div>
                  <span className="text-xs font-medium uppercase tracking-wider text-gray-400">
                    Konto {isLoggedIn ? '(sesja aktywna)' : '(podgląd demo)'}
                  </span>
                  <h2 className="text-xl font-semibold text-gray-900">
                    {user.first_name || 'Użytkownik'}
                  </h2>
                  <p className="text-sm text-gray-600">{user.email}</p>
                </div>

                <div className="rounded-xl bg-red-50 px-4 py-3 text-right">
                  <p className="text-xs font-medium uppercase tracking-wider text-red-700">
                    Punkty lojalnościowe
                  </p>
                  <p className="text-2xl font-bold text-red-600">
                    {user.loyalty_card.points_balance} pkt
                  </p>
                </div>
              </div>

              <dl className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <div className="rounded-xl bg-gray-50 p-3.5">
                  <dt className="text-xs font-medium text-gray-500">Adres e-mail</dt>
                  <dd className="mt-0.5 text-sm font-medium text-gray-900">
                    {user.email}
                  </dd>
                </div>

                <div className="rounded-xl bg-gray-50 p-3.5">
                  <dt className="text-xs font-medium text-gray-500">Numer telefonu</dt>
                  <dd className="mt-0.5 text-sm font-medium text-gray-900">
                    {user.phone_number || 'Nie podano'}
                  </dd>
                </div>

                <div className="rounded-xl bg-gray-50 p-3.5">
                  <dt className="text-xs font-medium text-gray-500">Numer karty</dt>
                  <dd className="mt-0.5 font-mono text-sm font-medium text-gray-900">
                    {user.loyalty_card.card_number}
                  </dd>
                </div>

                <div className="rounded-xl bg-gray-50 p-3.5">
                  <dt className="text-xs font-medium text-gray-500">Format karty</dt>
                  <dd className="mt-0.5 text-sm font-medium text-gray-900">
                    {user.loyalty_card.barcode_format}
                  </dd>
                </div>
              </dl>
            </section>

            {/* Podstawowe ustawienia */}
            <section className="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
              <h3 className="mb-4 text-base font-semibold text-gray-900">
                Podstawowe ustawienia
              </h3>

              <div className="divide-y divide-gray-100">
                <div className="flex items-center justify-between gap-4 py-3">
                  <div>
                    <p className="text-sm font-medium text-gray-900">
                      Powiadomienia PUSH
                    </p>
                    <p className="text-xs text-gray-500">
                      Informacje o promocjach i punktach w aplikacji.
                    </p>
                  </div>
                  <button
                    type="button"
                    disabled={savingConsent === 'marketing_push'}
                    onClick={() => handleToggleConsent('marketing_push')}
                    className={`rounded-lg px-3.5 py-1.5 text-xs font-semibold transition-colors ${
                      user.consents.marketing_push
                        ? 'bg-red-600 text-white hover:bg-red-700'
                        : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                    }`}
                  >
                    {user.consents.marketing_push ? 'Włączone' : 'Wyłączone'}
                  </button>
                </div>

                <div className="flex items-center justify-between gap-4 py-3">
                  <div>
                    <p className="text-sm font-medium text-gray-900">
                      Wiadomości SMS
                    </p>
                    <p className="text-xs text-gray-500">
                      Powiadomienia SMS o ofertach specjalnych.
                    </p>
                  </div>
                  <button
                    type="button"
                    disabled={savingConsent === 'marketing_sms'}
                    onClick={() => handleToggleConsent('marketing_sms')}
                    className={`rounded-lg px-3.5 py-1.5 text-xs font-semibold transition-colors ${
                      user.consents.marketing_sms
                        ? 'bg-red-600 text-white hover:bg-red-700'
                        : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                    }`}
                  >
                    {user.consents.marketing_sms ? 'Włączone' : 'Wyłączone'}
                  </button>
                </div>
              </div>
            </section>
          </div>
        </div>
      </main>
    </div>
  );
}