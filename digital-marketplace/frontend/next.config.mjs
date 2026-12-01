const backend = process.env.BACKEND_URL || "http://localhost:8000";
export default {
  async rewrites() { return [{ source: "/api/:path*", destination: `${backend}/api/:path*` }]; },
  poweredByHeader: false,
  async headers() {
    const prod = process.env.NODE_ENV === "production";
    const csp = ["default-src 'self'", "img-src 'self' data:", prod ? "script-src 'self' 'unsafe-inline'" : "script-src 'self' 'unsafe-inline' 'unsafe-eval'",
      "style-src 'self' 'unsafe-inline'", "connect-src 'self'", "frame-ancestors 'none'", "base-uri 'self'", "form-action 'self'", "object-src 'none'"].join("; ");
    return [{ source: "/(.*)", headers: [{ key: "Content-Security-Policy", value: csp }, { key: "X-Content-Type-Options", value: "nosniff" },
      { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" }, { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" }] }];
  },
};
