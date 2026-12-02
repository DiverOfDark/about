import type { Metadata, Viewport } from "next";
import localFont from "next/font/local";
import "./globals.css";

// Self-hosted copies of the Google Fonts files the site used before (latin, variable
// weight; OFL licenses next to them), so builds never download fonts from Google.
const geist = localFont({
  src: "./fonts/geist-latin.woff2",
  weight: "400 700",
  variable: "--font-geist",
  display: "swap",
});

const inter = localFont({
  src: "./fonts/inter-latin.woff2",
  weight: "300 700",
  variable: "--font-inter",
  display: "swap",
});

const jetbrains = localFont({
  src: "./fonts/jetbrains-mono-latin.woff2",
  weight: "400 600",
  variable: "--font-jetbrains-mono",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Kirill Orlov — Vice President @ Solactive",
  description:
    "Vice President at Solactive. Fourteen years of Java, Kubernetes, and CI/CD. Platform & trading infrastructure. Berlin, DE.",
  icons: {
    icon: "/logo.png",
  },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#000000",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html
      lang="en"
      data-theme="dark"
      className={`${geist.variable} ${inter.variable} ${jetbrains.variable}`}
      suppressHydrationWarning
    >
      <body>{children}</body>
    </html>
  );
}
