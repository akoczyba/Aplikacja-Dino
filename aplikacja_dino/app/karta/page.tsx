'use client';

import { useCallback, useEffect, useRef, useState } from 'react';
import Link from 'next/link';
import Image from 'next/image';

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
};

const DEMO_POINTS_AMOUNT = 50;

function BarcodeCanvas({
  value,
  format,
}: {
  value: string;
  format: string;
}) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const cleanValue = value.replace(/\s+/g, '') || '2901234567890';
    const width = 320;
    const height = 96;
    canvas.width = width;
    canvas.height = height;

    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 0, width, height);

    const bars: number[] = [];
    for (let i = 0; i < cleanValue.length; i++) {
      const charCode = cleanValue.charCodeAt(i);
      const pattern = ((charCode * (i + 3)) % 7) + 1;
      for (let bit = 0; bit < 4; bit++) {
        const isBar = (pattern + bit) % 2 === 0;
        const barWidth = isBar ? ((charCode + bit) % 3) + 1 : 0;
        bars.push(barWidth);
        bars.push(0);
      }
    }

    const totalUnits = bars.reduce((acc, w) => acc + Math.max(w, 1), 0) || 1;
    const paddingX = 16;
    const usableWidth = width - paddingX * 2;
    const scale = usableWidth / totalUnits;

    let cursorX = paddingX;
    ctx.fillStyle = '#111827';

    for (const unitWidth of bars) {
      if (unitWidth > 0) {
        ctx.fillRect(cursorX, 10, Math.max(unitWidth * scale, 1.5), 62);
      }
      cursorX += Math.max(unitWidth, 1) * scale;
    }

    ctx.fillStyle = '#374151';
    ctx.font =
      '600 13px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace';
    ctx.textAlign = 'center';
    ctx.fillText(`${cleanValue} (${format})`, width / 2, 88);
  }, [value, format]);

  return (
    <div className="flex flex-col items-center justify-center rounded-xl border border-gray-200 bg-white p-4">
      <canvas
        ref={canvasRef}
        aria-label={`Kod kreskowy karty ${value}`}
        className="h-auto max-w-full"
      />
    </div>
  );
}

export default function CardPage() {
  const [user, setUser] = useState<UserProfile>(DEFAULT_DEMO_USER);
  const [addingPoints, setAddingPoints] = useState(false);
  const [feedback, setFeedback] = useState<{
    type: 'success' | 'info';
    message: string;
  } | null>(null);

  const getToken = () =>
    typeof window !== 'undefined'
      ? localStorage.getItem('access_token') || localStorage.getItem('token')
      : null;

  const syncUserIfPossible = useCallback(async () => {
    const token = getToken();
    if (!token) return;

    try {
      const response = await fetch('/users/me', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (response.ok) {
        const result = await response.json();
        if (result.success && result.data?.loyalty_card) {
          setUser(result.data);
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
            setFeedback({
              type: 'success',
              message: `Naliczono +${DEMO_POINTS_AMOUNT} pkt w trybie demo.`,
            });
            setAddingPoints(false);
            return;
          }
        }
      } catch {
        // Jeśli endpoint nie odpowiada, naliczamy punkty lokalnie
      }
    }

    setUser((prev) => ({
      ...prev,
      loyalty_card: {
        ...prev.loyalty_card,
        points_balance: prev.loyalty_card.points_balance + DEMO_POINTS_AMOUNT,
      },
    }));

    setFeedback({
      type: 'success',
      message: `Naliczono +${DEMO_POINTS_AMOUNT} pkt w trybie demo (lokalnie).`,
    });
    setAddingPoints(false);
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
            className="rounded-lg bg-red-500 px-4 py-2.5 text-sm font-medium text-white transition-colors"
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
            className="rounded-lg bg-red-50 px-4 py-2.5 text-sm font-medium text-gray-900 transition-colors hover:bg-red-200"
          >
            Profil
          </Link>
        </nav>
      </aside>

      {/* Główna treść strony */}
      <main className="pt-16 pl-64">
        <div className="max-w-3xl p-8">
          <h1 className="mb-2 text-2xl font-bold">Karta lojalnościowa</h1>
          <p className="mb-6 text-gray-600">
            Zeskanuj kod kreskowy przy kasie i sprawdzaj swoje aktualne saldo punktów.
          </p>

          <div className="space-y-6">
            {/* Karta użytkownika: saldo punktów + kod kreskowy */}
            <section className="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm">
              <div className="mb-6 flex flex-wrap items-start justify-between gap-4 border-b border-gray-100 pb-4">
                <div>
                  <p className="text-xs font-medium uppercase tracking-wider text-gray-400">
                    Posiadacz karty
                  </p>
                  <h2 className="text-lg font-semibold text-gray-900">
                    {user.first_name || user.email}
                  </h2>
                  <p className="text-xs text-gray-500">
                    Format: {user.loyalty_card.barcode_format}
                  </p>
                </div>

                <div className="rounded-xl bg-red-50 px-4 py-3 text-right">
                  <p className="text-xs font-medium uppercase tracking-wider text-red-700">
                    Aktualne saldo
                  </p>
                  <p className="text-2xl font-bold text-red-600">
                    {user.loyalty_card.points_balance} pkt
                  </p>
                </div>
              </div>

              <div className="space-y-2">
                <p className="text-sm font-medium text-gray-700">
                  Kod kreskowy karty
                </p>
                <BarcodeCanvas
                  value={user.loyalty_card.card_number}
                  format={user.loyalty_card.barcode_format}
                />
              </div>
            </section>

            {/* Sekcja trybu demo */}
            <section className="rounded-2xl border border-dashed border-amber-300 bg-amber-50/60 p-6">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <span className="inline-block rounded-full bg-amber-200/80 px-2.5 py-0.5 text-xs font-semibold text-amber-900">
                    TRYB DEMO
                  </span>
                  <h3 className="mt-1 text-base font-semibold text-gray-900">
                    Testowe naliczanie punktów
                  </h3>
                  <p className="text-sm text-gray-600">
                    Symuluje zeskanowanie karty i dodaje +{DEMO_POINTS_AMOUNT} pkt do salda.
                  </p>
                </div>

                <button
                  type="button"
                  onClick={handleDemoAddPoints}
                  disabled={addingPoints}
                  className="rounded-lg bg-amber-600 px-4 py-2.5 text-sm font-medium text-white transition-colors hover:bg-amber-700 disabled:cursor-not-allowed disabled:opacity-60"
                >
                  {addingPoints
                    ? 'Naliczanie...'
                    : `Demo: +${DEMO_POINTS_AMOUNT} pkt`}
                </button>
              </div>

              {feedback && (
                <p className="mt-4 text-sm font-medium text-green-700">
                  {feedback.message}
                </p>
              )}
            </section>
          </div>
        </div>
      </main>
    </div>
  );
}