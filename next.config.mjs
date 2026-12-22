/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "standalone",
  images: {
    unoptimized: true,
  },
  // Static year-in-review deck in public/wrapped-2026/: serve it at the short URL too
  async rewrites() {
    return [{ source: "/wrapped-2026", destination: "/wrapped-2026/index.html" }];
  },
};

export default nextConfig;
