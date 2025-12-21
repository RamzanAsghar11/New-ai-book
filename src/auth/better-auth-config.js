/**
 * Better Auth client configuration for the Physical AI & Humanoid Robotics website
 */
import { createAuth } from "@better-auth/client";

export const auth = createAuth({
  baseURL: process.env.BETTER_AUTH_URL || "http://localhost:3000",
  fetch: globalThis.fetch,
});