/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  
  // Remove deprecated swcMinify (enabled by default in Next.js 16)
  // swcMinify: true,  // ← DELETE THIS LINE
  
  // Update images configuration (replace deprecated domains)
  images: {
    remotePatterns: [
      {
        protocol: 'http',
        hostname: 'localhost',
        port: '',
        pathname: '/**',
      },
      {
        protocol: 'https',
        hostname: '**',
        port: '',
        pathname: '/**',
      },
    ],
  },
  
  // Add Turbopack configuration (required for Next.js 16)
  turbopack: {
    // Optional: Configure Turbopack specific settings
    // https://nextjs.org/docs/app/api-reference/next-config-js/turbopack
  },
  
  // API rewrites (works with both webpack and turbopack)
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8000/api/:path*',
      },
    ];
  },
  
  // Remove custom webpack config if not needed
  // Or keep it but note the warning
  webpack: (config, { isServer }) => {
    // Only apply if you need custom webpack config
    if (!isServer) {
      config.resolve.fallback = {
        fs: false,
        path: false,
        os: false,
      };
    }
    return config;
  },
}

module.exports = nextConfig