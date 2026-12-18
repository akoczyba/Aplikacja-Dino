"use client";
import { useEffect, useState } from "react";
import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  ShoppingCart,
  CreditCard,
  TicketPercent,
  User,
  type LucideIcon,
} from "lucide-react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

interface NavItem {
  href: string;
  label: string;
  icon: LucideIcon;
}

const NAV_ITEMS: NavItem[] = [
  { href: "/", label: "Pulpit", icon: LayoutDashboard },
  { href: "/lista", label: "Lista Zakupów", icon: ShoppingCart },
  { href: "/karta", label: "Karta", icon: CreditCard },
  { href: "/kupony", label: "Kupony", icon: TicketPercent },
  { href: "/profil", label: "Profil", icon: User },
];

interface UserProfile {
  id: string;
  email: string;
  first_name: string | null;
  phone_number: string | null;
  loyalty_card: {
    card_number: string;
    points_balance: number;
    barcode_format: string;
  };
}

const AUTH_ROUTES = ["/login", "/register"];

export default function Header() {
  const pathname = usePathname();
  const showAside = !AUTH_ROUTES.includes(pathname);

  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchUser = async () => {
      setLoading(true);
      try {
        const token =
          localStorage.getItem("access_token") ||
          localStorage.getItem("token");

        if (!token) {
          setUser(null);
          setLoading(false);
          return;
        }

        const response = await fetch(`${API_URL}/users/me`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        });

        if (response.ok) {
          const result = await response.json();
          if (result.success && result.data) {
            setUser(result.data);
          } else {
            setUser(null);
          }
        } else {
          setUser(null);
        }
      } catch (error) {
        console.error("Błąd podczas pobierania danych użytkownika:", error);
        setUser(null);
      } finally {
        setLoading(false);
      }
    };

    fetchUser();

    const onAuthChange = () => {
      fetchUser();
    };

    window.addEventListener("auth-change", onAuthChange);
    window.addEventListener("storage", onAuthChange);

    return () => {
      window.removeEventListener("auth-change", onAuthChange);
      window.removeEventListener("storage", onAuthChange);
    };
  }, [pathname]);

  const displayName = user?.first_name || user?.email;

  return (
    <>
      <header className="fixed top-0 left-0 right-0 z-50 flex h-16 items-center justify-between border-b border-gray-200 bg-white shadow-sm">
        <div className="flex h-full items-center gap-3">
          <div className="flex h-full items-center gap-3 px-6.5 h-full w-[var(--asidenav)] ">
            <Image
              src="/logo.png"
              alt="Logo aplikacji"
              width={120}
              height={36}
              style={{ width: "auto", height: "auto" }}
              className="object-contain"
            />
          </div>
          {!loading && displayName && (
            <span className="ml-2 inline-flex h-full items-center text-base font-medium text-gray-700">
              Cześć, {displayName}!
            </span>
          )}
        </div>

        <div>
          {!loading && !user && (
            <Link
              href="/login"
              className="rounded-lg bg-red-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-red-700"
            >
              Logowanie
            </Link>
          )}
        </div>
      </header>

      {showAside && (
        <aside className="fixed top-16 left-0 bottom-0 z-40 w-[var(--asidenav)] border-r border-gray-200 bg-white p-4">
          <nav className="flex flex-col space-y-2">
            {NAV_ITEMS.map(({ href, label, icon: Icon }) => {
              const isActive =
                href === "/" ? pathname === "/" : pathname.startsWith(href);

              return (
                <Link
                  key={href}
                  href={href}
                  aria-current={isActive ? "page" : undefined}
                  className={`flex items-center gap-2.5 rounded-lg px-4 py-2.5 text-sm font-medium transition-colors ${
                    isActive
                      ? "bg-red-500 text-white hover:bg-red-600"
                      : "bg-red-50 text-gray-900 hover:bg-red-200"
                  }`}
                >
                  <Icon className="h-4 w-4 shrink-0" aria-hidden="true" />
                  <span>{label}</span>
                </Link>
              );
            })}
          </nav>
        </aside>
      )}
    </>
  );
}