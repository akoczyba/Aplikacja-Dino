"use client";

import { useState, FormEvent } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function Register() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [firstName, setFirstName] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [termsAccepted, setTermsAccepted] = useState(false);
  const [privacyPolicyAccepted, setPrivacyPolicyAccepted] = useState(false);
  const [marketingPush, setMarketingPush] = useState(false);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setError("");

    if (!email || !password || !confirmPassword) {
      setError("Wypełnij wszystkie wymagane pola.");
      return;
    }

    if (password.length < 8) {
      setError("Hasło musi mieć co najmniej 8 znaków.");
      return;
    }

    if (password !== confirmPassword) {
      setError("Hasła nie są identyczne.");
      return;
    }

    if (!termsAccepted || !privacyPolicyAccepted) {
      setError("Zaakceptuj regulamin oraz politykę prywatności.");
      return;
    }

    setLoading(true);
    try {
      const res = await fetch(`${API_URL}/auth/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email,
          password,
          first_name: firstName.trim() || null,
          terms_accepted: termsAccepted,
          privacy_policy_accepted: privacyPolicyAccepted,
          marketing_push: marketingPush,
          marketing_sms: false,
        }),
      });

      const data = await res.json();

      if (!res.ok || !data.success) {
        const firstFieldError = data.field_errors
          ? Object.values(data.field_errors)[0]
          : null;
        setError(
          (typeof firstFieldError === "string" && firstFieldError) ||
            data.message ||
            "Błąd rejestracji."
        );
        return;
      }

      const accessToken = data.data?.token?.access_token;
      if (accessToken) {
        localStorage.setItem("access_token", accessToken);
      }

      router.refresh();
      router.push("/");
    } catch {
      setError("Nie udało się połączyć z serwerem.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-gray-100 px-4 py-8">
      <div className="w-full max-w-sm rounded-lg bg-white p-6 shadow-md">
        <h1 className="mb-6 text-center text-2xl font-bold text-gray-800">
          Rejestracja
        </h1>

        <form onSubmit={handleSubmit} className="space-y-4">
          {error && (
            <p className="rounded bg-red-100 p-2 text-center text-sm text-red-600">
              {error}
            </p>
          )}

          <div>
            <label className="mb-1 block text-sm font-medium text-gray-700">
              Email
            </label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="jan@kowalski.pl"
              className="w-full rounded border border-gray-300 px-3 py-2 text-black focus:border-red-500 focus:outline-none"
            />
          </div>

          <div>
            <label className="mb-1 block text-sm font-medium text-gray-700">
              Imię
            </label>
            <input
              type="text"
              value={firstName}
              onChange={(e) => setFirstName(e.target.value)}
              placeholder="Jan"
              className="w-full rounded border border-gray-300 px-3 py-2 text-black focus:border-red-500 focus:outline-none"
            />
          </div>

          <div>
            <label className="mb-1 block text-sm font-medium text-gray-700">
              Hasło
            </label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Minimum 8 znaków"
              className="w-full rounded border border-gray-300 px-3 py-2 text-black focus:border-red-500 focus:outline-none"
            />
          </div>

          <div>
            <label className="mb-1 block text-sm font-medium text-gray-700">
              Powtórz hasło
            </label>
            <input
              type="password"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
              placeholder="••••••••"
              className="w-full rounded border border-gray-300 px-3 py-2 text-black focus:border-red-500 focus:outline-none"
            />
          </div>

          <div className="space-y-2 text-xs text-gray-700">
            <label className="flex items-start gap-2">
              <input
                type="checkbox"
                checked={termsAccepted}
                onChange={(e) => setTermsAccepted(e.target.checked)}
                className="mt-0.5"
              />
              <span>Akceptuję regulamin aplikacji (wymagane)</span>
            </label>

            <label className="flex items-start gap-2">
              <input
                type="checkbox"
                checked={privacyPolicyAccepted}
                onChange={(e) => setPrivacyPolicyAccepted(e.target.checked)}
                className="mt-0.5"
              />
              <span>Akceptuję politykę prywatności RODO (wymagane)</span>
            </label>

            <label className="flex items-start gap-2">
              <input
                type="checkbox"
                checked={marketingPush}
                onChange={(e) => setMarketingPush(e.target.checked)}
                className="mt-0.5"
              />
              <span>Chcę otrzymywać powiadomienia push o promocjach</span>
            </label>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded bg-red-600 py-2 font-semibold text-white transition hover:bg-red-700 disabled:opacity-50"
          >
            {loading ? "Tworzenie konta..." : "Zarejestruj się"}
          </button>
        </form>

        <div className="mt-4 border-t border-gray-200 pt-4 text-center">
          <Link
            href="/login"
            className="inline-block w-full rounded border border-gray-300 py-2 text-sm font-medium text-gray-700 transition hover:bg-gray-50"
          >
            Posiadam już konto
          </Link>
        </div>
      </div>
    </div>
  );
}