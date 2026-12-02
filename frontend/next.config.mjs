/** @type {import('next').NextConfig} */
const nextConfig = {
  // 页面统一请求同域的 /api。香港服务器上由 Caddy 直接转给后端；
  // 其他部署（如 Cloudflare）走这条转发规则。
  async rewrites() {
    const target = process.env.API_ORIGIN || 'https://6yao-project-2026-production.up.railway.app';
    return [{ source: '/api/:path*', destination: `${target}/:path*` }];
  },
};

export default nextConfig;
