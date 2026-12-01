import { defineConfig, devices } from "@playwright/test";
const exe = process.env.CHROMIUM_PATH;
export default defineConfig({
  testDir: "e2e", timeout: 60_000, workers: 1, reporter: [["list"]],
  use: { baseURL: process.env.E2E_BASE_URL || "http://localhost:3000", trace: "off", launchOptions: exe ? { executablePath: exe, args: ["--no-sandbox"] } : { args: ["--no-sandbox"] } },
  projects: [{ name: "desktop", use: { viewport: { width: 1280, height: 800 } } }, { name: "tablet", use: { viewport: { width: 820, height: 1180 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } }, { name: "mobile", use: { ...devices["Pixel 7"] } }],
});
