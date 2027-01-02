import { defineConfig } from "astro/config";
import react from "@astrojs/react";
import sitemap from "@astrojs/sitemap";

export default defineConfig({
  site: "https://offstep.github.io",
  base: "/open-assistant-skills",
  integrations: [react(), sitemap()],
  output: "static",
  build: { format: "directory" }
});
