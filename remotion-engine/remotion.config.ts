import { Config } from "@remotion/cli/config";

const DEFAULT_EDGE_PATH =
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";

const browserExecutable =
  process.env.SKILL_VA_BROWSER && process.env.SKILL_VA_BROWSER.trim() !== ""
    ? process.env.SKILL_VA_BROWSER.trim()
    : DEFAULT_EDGE_PATH;

Config.setBrowserExecutable(browserExecutable);
Config.setPixelFormat("yuv420p");
