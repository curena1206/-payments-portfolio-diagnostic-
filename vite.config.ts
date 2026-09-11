import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

export default defineConfig({
  base: "/pfi/",
  build: {
    outDir: "dist/pfi",
  },
  server: {
    proxy: {
      "/pfi/api": "http://127.0.0.1:8765",
    },
  },
  plugins: [react()],
  test: {
    environment: "jsdom",
    setupFiles: ["./tests/setup.ts"],
    include: ["tests/**/*.test.ts", "tests/**/*.test.tsx"],
  },
});
