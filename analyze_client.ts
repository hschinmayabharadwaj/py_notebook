/**
 * ManasMitra (.pkl Model Integration)
 * ====================================
 * For: https://github.com/hschinmayabharadwaj/VoiceAgent
 * Live: https://voice-agent-ai-new.vercel.app
 *
 * INTEGRATION GUIDE — 3 steps to connect your .pkl model to ManasMitra:
 *
 * ──────────────────────────────────────────────────────────
 * STEP 1: Copy src-lib-analyze-behavior.ts into your repo
 * ──────────────────────────────────────────────────────────
 *   Copy the file to:  VoiceAgent/src/lib/analyze-behavior.ts
 *
 * ──────────────────────────────────────────────────────────
 * STEP 2: Add import to src/app/page.tsx (line ~8)
 * ──────────────────────────────────────────────────────────
 *   import { checkAndIntervene } from '@/lib/analyze-behavior';
 *
 * ──────────────────────────────────────────────────────────
 * STEP 3: Modify handleSendMessage in src/app/page.tsx
 * ──────────────────────────────────────────────────────────
 *   See page-tsx-changes.ts for the exact replacement code.
 *   The only change: add a `checkAndIntervene(text)` call
 *   BEFORE calling `voiceAgent()`. If risk is detected,
 *   skip the normal AI flow and use the crisis response.
 *
 * ──────────────────────────────────────────────────────────
 * DEPLOYMENT:
 * ──────────────────────────────────────────────────────────
 *   1. Deploy api_server.py to Render/Railway/etc.
 *   2. Set env var in Vercel:
 *      ANALYSIS_API_URL=https://your-api.onrender.com
 *   3. Redeploy ManasMitra on Vercel
 *
 * ──────────────────────────────────────────────────────────
 * FLOW:
 * ──────────────────────────────────────────────────────────
 *
 *   User speaks/types
 *       ↓
 *   page.tsx handleSendMessage()
 *       ↓
 *   checkAndIntervene(text)  ← calls Python .pkl API
 *       ↓
 *   risk_level === "high" or "medium"?
 *       ├── YES → Return crisis support response + voice
 *       └── NO  → Normal voiceAgent() flow (Gemini 2.5 Flash)
 */

export {};
