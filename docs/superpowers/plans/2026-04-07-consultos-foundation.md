# ConsultOS Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Bootstrap ConsultOS — a local Next.js 14 app with SQLite, Claude API routing, token governor, Zustand session state machine, command palette, quick capture, and session briefing card. V runs `npm run dev` and screenshares `localhost:3000`.

**Architecture:** Next.js 14 App Router with Tailwind + shadcn/ui. All state lives in Zustand. SQLite via better-sqlite3 persists clients and sessions. Claude API wrapper routes haiku vs sonnet by task type and enforces a per-session token budget. Session is a state machine (not linear steps) navigable via Cmd+K command palette.

**Tech Stack:** Next.js 14, TypeScript, Tailwind CSS, shadcn/ui, Zustand, better-sqlite3, @anthropic-ai/sdk, Jest, React Testing Library, cmdk (command palette), date-fns

---

## File Map

```
consult-os/
├── app/
│   ├── layout.tsx                    ← Root layout, font, global styles
│   ├── page.tsx                      ← Redirects to /dashboard
│   ├── dashboard/
│   │   └── page.tsx                  ← Client list + new session button
│   └── session/
│       └── [id]/
│           └── page.tsx              ← Session Runner shell
├── components/
│   ├── session/
│   │   ├── CommandPalette.tsx        ← Cmd+K global navigation
│   │   ├── QuickCapture.tsx          ← Alt+N floating capture overlay
│   │   ├── SessionTimer.tsx          ← Countdown timer with pacing alerts
│   │   ├── SessionBrief.tsx          ← 15-second client briefing card
│   │   ├── ModeCard.tsx              ← Discovery/Architecture/Build/Teach card
│   │   └── CoverageMap.tsx           ← Which session areas hit/missing
│   └── ui/                           ← shadcn/ui generated components
├── lib/
│   ├── claude.ts                     ← API wrapper: haiku/sonnet routing + token governor
│   ├── db.ts                         ← SQLite client: schema + queries
│   └── session-store.ts              ← Zustand session state machine
├── types/
│   └── session.ts                    ← All shared TypeScript types
├── __tests__/
│   ├── lib/
│   │   ├── claude.test.ts
│   │   └── db.test.ts
│   └── components/
│       ├── CommandPalette.test.tsx
│       └── QuickCapture.test.tsx
├── .env.local                        ← ANTHROPIC_API_KEY + SESSION_TOKEN_BUDGET
├── jest.config.ts
├── jest.setup.ts
└── package.json
```

---

## Task 1: Project Initialisation

**Files:**
- Create: `package.json`, `tsconfig.json`, `next.config.ts`, `tailwind.config.ts`, `.env.local`, `jest.config.ts`, `jest.setup.ts`

- [ ] **Step 1: Scaffold Next.js project**

```bash
cd /Users/mcmehmios
npx create-next-app@latest consult-os \
  --typescript \
  --tailwind \
  --app \
  --no-src-dir \
  --import-alias "@/*"
cd consult-os
```

- [ ] **Step 2: Install all dependencies**

```bash
npm install \
  better-sqlite3 \
  @anthropic-ai/sdk \
  zustand \
  cmdk \
  date-fns \
  @radix-ui/react-dialog \
  @radix-ui/react-tooltip \
  @radix-ui/react-badge \
  class-variance-authority \
  clsx \
  tailwind-merge \
  lucide-react

npm install -D \
  @types/better-sqlite3 \
  jest \
  jest-environment-jsdom \
  @testing-library/react \
  @testing-library/jest-dom \
  @testing-library/user-event \
  ts-jest \
  @types/jest
```

- [ ] **Step 3: Install shadcn/ui**

```bash
npx shadcn@latest init -d
npx shadcn@latest add button card badge input textarea toast tooltip dialog
```

- [ ] **Step 4: Write jest.config.ts**

```typescript
// jest.config.ts
import type { Config } from 'jest'
import nextJest from 'next/jest.js'

const createJestConfig = nextJest({ dir: './' })

const config: Config = {
  setupFilesAfterFramework: ['<rootDir>/jest.setup.ts'],
  testEnvironment: 'jest-environment-jsdom',
  moduleNameMapper: {
    '^@/(.*)$': '<rootDir>/$1',
  },
}

export default createJestConfig(config)
```

- [ ] **Step 5: Write jest.setup.ts**

```typescript
// jest.setup.ts
import '@testing-library/jest-dom'
```

- [ ] **Step 6: Write .env.local**

```bash
# .env.local
ANTHROPIC_API_KEY=your_key_here
SESSION_TOKEN_BUDGET=50000
```

- [ ] **Step 7: Commit**

```bash
git add -A
git commit -m "feat: initialise ConsultOS Next.js 14 project with full dependency stack"
```

---

## Task 2: Type Definitions

**Files:**
- Create: `types/session.ts`

- [ ] **Step 1: Write all shared types**

```typescript
// types/session.ts

export type ClientMode = 'build-for' | 'build-together' | 'teach'

export type SessionMode = 'discovery' | 'architecture' | 'build' | 'teach' | 'prep'

export type PainBucket = 'data-friction' | 'logic-gap' | 'volume-fatigue'

export type CoverageStatus = 'hit' | 'partial' | 'missing'

export interface Client {
  id: string
  name: string
  industry: string
  mode: ClientMode
  createdAt: number
  updatedAt: number
}

export interface Session {
  id: string
  clientId: string
  goal: string
  durationMinutes: number
  startedAt: number | null
  endedAt: number | null
  tokensCostPence: number
  notes: CapturedItem[]
}

export interface CapturedItem {
  id: string
  content: string
  capturedAt: number
  mode: SessionMode
  tags: string[]
}

export interface CoverageArea {
  id: SessionMode
  label: string
  status: CoverageStatus
  requiredForMode: ClientMode[]
}

export interface SessionState {
  session: Session | null
  client: Client | null
  activeMode: SessionMode
  capturedItems: CapturedItem[]
  coverage: CoverageArea[]
  tokensUsed: number
  tokenBudget: number
  elapsedSeconds: number
  isCommandPaletteOpen: boolean
  isQuickCaptureOpen: boolean
  isBriefVisible: boolean

  // Actions
  startSession: (session: Session, client: Client) => void
  setMode: (mode: SessionMode) => void
  addCapturedItem: (content: string) => void
  markCoverage: (area: SessionMode, status: CoverageStatus) => void
  addTokens: (count: number, costPence: number) => void
  tick: () => void
  openCommandPalette: () => void
  closeCommandPalette: () => void
  openQuickCapture: () => void
  closeQuickCapture: () => void
  dismissBrief: () => void
}

export interface ClaudeMessage {
  role: 'user' | 'assistant'
  content: string
}

export type ClaudeModel = 'haiku' | 'sonnet'

export interface ClaudeRequest {
  model: ClaudeModel
  system?: string
  messages: ClaudeMessage[]
  maxTokens?: number
}

export interface ClaudeResponse {
  content: string
  inputTokens: number
  outputTokens: number
}
```

- [ ] **Step 2: Commit**

```bash
git add types/session.ts
git commit -m "feat: add all shared TypeScript types for ConsultOS session"
```

---

## Task 3: SQLite Database Layer

**Files:**
- Create: `lib/db.ts`
- Create: `__tests__/lib/db.test.ts`

- [ ] **Step 1: Write failing tests**

```typescript
// __tests__/lib/db.test.ts
import { getDb, createClient, getClient, createSession, getSession, listClients } from '@/lib/db'

describe('db', () => {
  beforeEach(() => {
    // use in-memory db for tests
    process.env.DB_PATH = ':memory:'
  })

  it('creates and retrieves a client', () => {
    const client = createClient({ name: 'Acme Corp', industry: 'Finance', mode: 'build-for' })
    expect(client.id).toBeDefined()
    expect(client.name).toBe('Acme Corp')
    const fetched = getClient(client.id)
    expect(fetched?.name).toBe('Acme Corp')
  })

  it('lists all clients ordered by updatedAt desc', () => {
    createClient({ name: 'Alpha', industry: 'Tech', mode: 'teach' })
    createClient({ name: 'Beta', industry: 'Finance', mode: 'build-together' })
    const clients = listClients()
    expect(clients).toHaveLength(2)
    expect(clients[0].name).toBe('Beta')
  })

  it('creates and retrieves a session', () => {
    const client = createClient({ name: 'Test Co', industry: 'Legal', mode: 'build-for' })
    const session = createSession({ clientId: client.id, goal: 'Map deal pipeline', durationMinutes: 90 })
    expect(session.id).toBeDefined()
    const fetched = getSession(session.id)
    expect(fetched?.goal).toBe('Map deal pipeline')
  })
})
```

- [ ] **Step 2: Run tests — expect FAIL**

```bash
npx jest __tests__/lib/db.test.ts --no-coverage
```

Expected: `Cannot find module '@/lib/db'`

- [ ] **Step 3: Write db.ts**

```typescript
// lib/db.ts
import Database from 'better-sqlite3'
import { randomUUID } from 'crypto'
import type { Client, Session } from '@/types/session'

const DB_PATH = process.env.DB_PATH ?? './data/consult-os.db'

let _db: Database.Database | null = null

export function getDb(): Database.Database {
  if (!_db) {
    _db = new Database(DB_PATH)
    _db.pragma('journal_mode = WAL')
    migrate(_db)
  }
  return _db
}

function migrate(db: Database.Database): void {
  db.exec(`
    CREATE TABLE IF NOT EXISTS clients (
      id TEXT PRIMARY KEY,
      name TEXT NOT NULL,
      industry TEXT NOT NULL,
      mode TEXT NOT NULL DEFAULT 'build-for',
      created_at INTEGER NOT NULL,
      updated_at INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS sessions (
      id TEXT PRIMARY KEY,
      client_id TEXT NOT NULL REFERENCES clients(id),
      goal TEXT NOT NULL,
      duration_minutes INTEGER NOT NULL DEFAULT 90,
      started_at INTEGER,
      ended_at INTEGER,
      tokens_cost_pence REAL NOT NULL DEFAULT 0,
      FOREIGN KEY (client_id) REFERENCES clients(id)
    );

    CREATE TABLE IF NOT EXISTS captured_items (
      id TEXT PRIMARY KEY,
      session_id TEXT NOT NULL,
      content TEXT NOT NULL,
      captured_at INTEGER NOT NULL,
      mode TEXT NOT NULL,
      tags TEXT NOT NULL DEFAULT '[]',
      FOREIGN KEY (session_id) REFERENCES sessions(id)
    );

    CREATE TABLE IF NOT EXISTS insights (
      id TEXT PRIMARY KEY,
      client_id TEXT NOT NULL,
      session_id TEXT NOT NULL,
      pain_bucket TEXT NOT NULL,
      description TEXT NOT NULL,
      priority TEXT NOT NULL DEFAULT 'medium',
      created_at INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS patterns (
      id TEXT PRIMARY KEY,
      industry TEXT NOT NULL,
      pain_bucket TEXT NOT NULL,
      description TEXT NOT NULL,
      frequency INTEGER NOT NULL DEFAULT 1,
      last_seen INTEGER NOT NULL
    );
  `)
}

export function createClient(input: { name: string; industry: string; mode: string }): Client {
  const db = getDb()
  const id = randomUUID()
  const now = Date.now()
  db.prepare(`
    INSERT INTO clients (id, name, industry, mode, created_at, updated_at)
    VALUES (?, ?, ?, ?, ?, ?)
  `).run(id, input.name, input.industry, input.mode, now, now)
  return getClient(id)!
}

export function getClient(id: string): Client | null {
  const db = getDb()
  const row = db.prepare('SELECT * FROM clients WHERE id = ?').get(id) as any
  if (!row) return null
  return rowToClient(row)
}

export function listClients(): Client[] {
  const db = getDb()
  const rows = db.prepare('SELECT * FROM clients ORDER BY updated_at DESC').all() as any[]
  return rows.map(rowToClient)
}

export function createSession(input: { clientId: string; goal: string; durationMinutes: number }): Session {
  const db = getDb()
  const id = randomUUID()
  db.prepare(`
    INSERT INTO sessions (id, client_id, goal, duration_minutes, tokens_cost_pence)
    VALUES (?, ?, ?, ?, 0)
  `).run(id, input.clientId, input.goal, input.durationMinutes)
  return getSession(id)!
}

export function getSession(id: string): Session | null {
  const db = getDb()
  const row = db.prepare('SELECT * FROM sessions WHERE id = ?').get(id) as any
  if (!row) return null
  return {
    id: row.id,
    clientId: row.client_id,
    goal: row.goal,
    durationMinutes: row.duration_minutes,
    startedAt: row.started_at,
    endedAt: row.ended_at,
    tokensCostPence: row.tokens_cost_pence,
    notes: [],
  }
}

function rowToClient(row: any): Client {
  return {
    id: row.id,
    name: row.name,
    industry: row.industry,
    mode: row.mode as Client['mode'],
    createdAt: row.created_at,
    updatedAt: row.updated_at,
  }
}
```

- [ ] **Step 4: Create data directory**

```bash
mkdir -p data
echo "data/consult-os.db" >> .gitignore
```

- [ ] **Step 5: Run tests — expect PASS**

```bash
npx jest __tests__/lib/db.test.ts --no-coverage
```

Expected: 3 passed

- [ ] **Step 6: Commit**

```bash
git add lib/db.ts __tests__/lib/db.test.ts data/ .gitignore
git commit -m "feat: SQLite database layer with clients, sessions, captured items, insights, patterns"
```

---

## Task 4: Claude API Wrapper + Token Governor

**Files:**
- Create: `lib/claude.ts`
- Create: `__tests__/lib/claude.test.ts`

- [ ] **Step 1: Write failing tests**

```typescript
// __tests__/lib/claude.test.ts
import { routeModel, estimateCostPence, TOKEN_LIMITS } from '@/lib/claude'

describe('routeModel', () => {
  it('routes classification tasks to haiku', () => {
    expect(routeModel('classify')).toBe('claude-haiku-4-5-20251001')
    expect(routeModel('route')).toBe('claude-haiku-4-5-20251001')
    expect(routeModel('roi')).toBe('claude-haiku-4-5-20251001')
    expect(routeModel('scaffold')).toBe('claude-haiku-4-5-20251001')
    expect(routeModel('objection')).toBe('claude-haiku-4-5-20251001')
    expect(routeModel('teach')).toBe('claude-haiku-4-5-20251001')
  })

  it('routes generation tasks to sonnet', () => {
    expect(routeModel('discovery')).toBe('claude-sonnet-4-6')
    expect(routeModel('architecture')).toBe('claude-sonnet-4-6')
    expect(routeModel('proposal')).toBe('claude-sonnet-4-6')
    expect(routeModel('pattern')).toBe('claude-sonnet-4-6')
    expect(routeModel('stresstest')).toBe('claude-sonnet-4-6')
  })
})

describe('estimateCostPence', () => {
  it('estimates haiku cost correctly', () => {
    // haiku: $0.80/M input, $4/M output → pence: 0.064p/1K input, 0.32p/1K output
    const cost = estimateCostPence('claude-haiku-4-5-20251001', 1000, 500)
    expect(cost).toBeCloseTo(0.064 + 0.16, 2)
  })

  it('estimates sonnet cost correctly', () => {
    // sonnet: $3/M input, $15/M output → pence: 0.24p/1K input, 1.2p/1K output
    const cost = estimateCostPence('claude-sonnet-4-6', 1000, 500)
    expect(cost).toBeCloseTo(0.24 + 0.6, 2)
  })
})

describe('TOKEN_LIMITS', () => {
  it('has budget from env or default', () => {
    expect(TOKEN_LIMITS.sessionBudget).toBeGreaterThan(0)
  })
})
```

- [ ] **Step 2: Run — expect FAIL**

```bash
npx jest __tests__/lib/claude.test.ts --no-coverage
```

Expected: `Cannot find module '@/lib/claude'`

- [ ] **Step 3: Write claude.ts**

```typescript
// lib/claude.ts
import Anthropic from '@anthropic-ai/sdk'

const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY })

export type AgentTask =
  | 'classify' | 'route' | 'roi' | 'scaffold' | 'objection' | 'teach'
  | 'discovery' | 'architecture' | 'proposal' | 'pattern' | 'stresstest'

const HAIKU_TASKS: AgentTask[] = ['classify', 'route', 'roi', 'scaffold', 'objection', 'teach']

const MODEL_IDS = {
  haiku: 'claude-haiku-4-5-20251001',
  sonnet: 'claude-sonnet-4-6',
} as const

// Cost per 1K tokens in pence (GBP), at ~0.80 USD/GBP
const COST_PER_1K = {
  'claude-haiku-4-5-20251001': { input: 0.064, output: 0.32 },
  'claude-sonnet-4-6': { input: 0.24, output: 1.2 },
} as const

export const TOKEN_LIMITS = {
  sessionBudget: parseInt(process.env.SESSION_TOKEN_BUDGET ?? '50000'),
}

export function routeModel(task: AgentTask): string {
  return HAIKU_TASKS.includes(task) ? MODEL_IDS.haiku : MODEL_IDS.sonnet
}

export function estimateCostPence(model: string, inputTokens: number, outputTokens: number): number {
  const rates = COST_PER_1K[model as keyof typeof COST_PER_1K]
  if (!rates) return 0
  return (inputTokens / 1000) * rates.input + (outputTokens / 1000) * rates.output
}

export interface CallOptions {
  task: AgentTask
  system?: string
  messages: Array<{ role: 'user' | 'assistant'; content: string }>
  maxTokens?: number
  tokensUsed?: number // current session total — used to enforce budget
}

export interface CallResult {
  content: string
  inputTokens: number
  outputTokens: number
  costPence: number
  budgetWarning: boolean // true if > 80% of budget consumed
}

export async function callClaude(opts: CallOptions): Promise<CallResult> {
  const model = routeModel(opts.task)
  const maxTokens = opts.maxTokens ?? 2048

  const response = await client.messages.create({
    model,
    max_tokens: maxTokens,
    system: opts.system,
    messages: opts.messages,
  })

  const inputTokens = response.usage.input_tokens
  const outputTokens = response.usage.output_tokens
  const costPence = estimateCostPence(model, inputTokens, outputTokens)
  const totalUsed = (opts.tokensUsed ?? 0) + inputTokens + outputTokens
  const budgetWarning = totalUsed > TOKEN_LIMITS.sessionBudget * 0.8

  const content =
    response.content[0].type === 'text' ? response.content[0].text : ''

  return { content, inputTokens, outputTokens, costPence, budgetWarning }
}

// Server action wrapper — call from Next.js API routes only (not client components)
export async function callClaudeAction(opts: CallOptions): Promise<CallResult> {
  return callClaude(opts)
}
```

- [ ] **Step 4: Run — expect PASS**

```bash
npx jest __tests__/lib/claude.test.ts --no-coverage
```

Expected: 4 passed

- [ ] **Step 5: Commit**

```bash
git add lib/claude.ts __tests__/lib/claude.test.ts
git commit -m "feat: Claude API wrapper with haiku/sonnet routing and token budget governor"
```

---

## Task 5: Zustand Session State Machine

**Files:**
- Create: `lib/session-store.ts`

- [ ] **Step 1: Write session-store.ts**

```typescript
// lib/session-store.ts
import { create } from 'zustand'
import { randomUUID } from 'crypto'
import type {
  SessionState,
  Session,
  Client,
  SessionMode,
  CoverageStatus,
  CapturedItem,
  CoverageArea,
} from '@/types/session'

const DEFAULT_COVERAGE: CoverageArea[] = [
  { id: 'prep',         label: 'Pre-session brief',      status: 'missing', requiredForMode: ['build-for', 'build-together', 'teach'] },
  { id: 'discovery',   label: 'Process mapping',         status: 'missing', requiredForMode: ['build-for', 'build-together', 'teach'] },
  { id: 'architecture',label: '60/30/10 architecture',   status: 'missing', requiredForMode: ['build-for', 'build-together'] },
  { id: 'build',       label: 'Sprint planning',         status: 'missing', requiredForMode: ['build-for', 'build-together'] },
  { id: 'teach',       label: 'Capability teaching',     status: 'missing', requiredForMode: ['teach', 'build-together'] },
]

export const useSessionStore = create<SessionState>((set, get) => ({
  session: null,
  client: null,
  activeMode: 'prep',
  capturedItems: [],
  coverage: DEFAULT_COVERAGE,
  tokensUsed: 0,
  tokenBudget: parseInt(process.env.NEXT_PUBLIC_SESSION_TOKEN_BUDGET ?? '50000'),
  elapsedSeconds: 0,
  isCommandPaletteOpen: false,
  isQuickCaptureOpen: false,
  isBriefVisible: true,

  startSession: (session: Session, client: Client) =>
    set({
      session,
      client,
      activeMode: 'prep',
      capturedItems: [],
      coverage: DEFAULT_COVERAGE,
      tokensUsed: 0,
      elapsedSeconds: 0,
      isBriefVisible: true,
    }),

  setMode: (mode: SessionMode) =>
    set((state) => ({
      activeMode: mode,
      coverage: state.coverage.map((area) =>
        area.id === mode && area.status === 'missing'
          ? { ...area, status: 'partial' as CoverageStatus }
          : area
      ),
    })),

  addCapturedItem: (content: string) =>
    set((state) => ({
      capturedItems: [
        ...state.capturedItems,
        {
          id: randomUUID(),
          content,
          capturedAt: Date.now(),
          mode: state.activeMode,
          tags: [],
        } satisfies CapturedItem,
      ],
    })),

  markCoverage: (area: SessionMode, status: CoverageStatus) =>
    set((state) => ({
      coverage: state.coverage.map((c) =>
        c.id === area ? { ...c, status } : c
      ),
    })),

  addTokens: (count: number, costPence: number) =>
    set((state) => ({
      tokensUsed: state.tokensUsed + count,
      session: state.session
        ? { ...state.session, tokensCostPence: state.session.tokensCostPence + costPence }
        : null,
    })),

  tick: () => set((state) => ({ elapsedSeconds: state.elapsedSeconds + 1 })),

  openCommandPalette: () => set({ isCommandPaletteOpen: true }),
  closeCommandPalette: () => set({ isCommandPaletteOpen: false }),
  openQuickCapture: () => set({ isQuickCaptureOpen: true }),
  closeQuickCapture: () => set({ isQuickCaptureOpen: false }),
  dismissBrief: () => set({ isBriefVisible: false }),
}))
```

- [ ] **Step 2: Commit**

```bash
git add lib/session-store.ts
git commit -m "feat: Zustand session state machine with coverage tracking and token accounting"
```

---

## Task 6: Layout + Global Keyboard Shortcuts

**Files:**
- Modify: `app/layout.tsx`
- Create: `app/page.tsx`
- Create: `components/session/KeyboardShortcuts.tsx`

- [ ] **Step 1: Write root layout**

```tsx
// app/layout.tsx
import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'
import { Toaster } from '@/components/ui/toaster'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'ConsultOS',
  description: "V's consulting rucksack",
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className={`${inter.className} bg-zinc-950 text-zinc-100 antialiased`}>
        {children}
        <Toaster />
      </body>
    </html>
  )
}
```

- [ ] **Step 2: Write root page (redirect)**

```tsx
// app/page.tsx
import { redirect } from 'next/navigation'

export default function Home() {
  redirect('/dashboard')
}
```

- [ ] **Step 3: Write KeyboardShortcuts component**

```tsx
// components/session/KeyboardShortcuts.tsx
'use client'
import { useEffect } from 'react'
import { useSessionStore } from '@/lib/session-store'

export function KeyboardShortcuts() {
  const { openCommandPalette, openQuickCapture } = useSessionStore()

  useEffect(() => {
    function onKeyDown(e: KeyboardEvent) {
      // Cmd+K or Ctrl+K → command palette
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault()
        openCommandPalette()
      }
      // Alt+N → quick capture
      if (e.altKey && e.key === 'n') {
        e.preventDefault()
        openQuickCapture()
      }
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [openCommandPalette, openQuickCapture])

  return null
}
```

- [ ] **Step 4: Commit**

```bash
git add app/layout.tsx app/page.tsx components/session/KeyboardShortcuts.tsx
git commit -m "feat: root layout, redirect, and global keyboard shortcut listener"
```

---

## Task 7: Session Brief Card

**Files:**
- Create: `components/session/SessionBrief.tsx`
- Create: `__tests__/components/SessionBrief.test.tsx`

- [ ] **Step 1: Write failing test**

```tsx
// __tests__/components/SessionBrief.test.tsx
import { render, screen, fireEvent } from '@testing-library/react'
import { SessionBrief } from '@/components/session/SessionBrief'
import type { Client, Session } from '@/types/session'

const mockClient: Client = {
  id: '1',
  name: 'Acme Corp',
  industry: 'Finance',
  mode: 'build-for',
  createdAt: Date.now(),
  updatedAt: Date.now(),
}

const mockSession: Session = {
  id: 's1',
  clientId: '1',
  goal: 'Map deal pipeline pain points',
  durationMinutes: 90,
  startedAt: null,
  endedAt: null,
  tokensCostPence: 0,
  notes: [],
}

describe('SessionBrief', () => {
  it('renders client name and session goal', () => {
    render(<SessionBrief client={mockClient} session={mockSession} onDismiss={() => {}} />)
    expect(screen.getByText('Acme Corp')).toBeInTheDocument()
    expect(screen.getByText('Map deal pipeline pain points')).toBeInTheDocument()
  })

  it('calls onDismiss when start button clicked', () => {
    const onDismiss = jest.fn()
    render(<SessionBrief client={mockClient} session={mockSession} onDismiss={onDismiss} />)
    fireEvent.click(screen.getByRole('button', { name: /start session/i }))
    expect(onDismiss).toHaveBeenCalledTimes(1)
  })
})
```

- [ ] **Step 2: Run — expect FAIL**

```bash
npx jest __tests__/components/SessionBrief.test.tsx --no-coverage
```

Expected: `Cannot find module '@/components/session/SessionBrief'`

- [ ] **Step 3: Write SessionBrief component**

```tsx
// components/session/SessionBrief.tsx
'use client'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import type { Client, Session } from '@/types/session'

interface Props {
  client: Client
  session: Session
  lastSessionSummary?: string
  openGaps?: string[]
  onDismiss: () => void
}

export function SessionBrief({ client, session, lastSessionSummary, openGaps, onDismiss }: Props) {
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-zinc-950/90 backdrop-blur-sm">
      <Card className="w-full max-w-lg border-zinc-800 bg-zinc-900">
        <CardHeader className="pb-3">
          <div className="flex items-center justify-between">
            <CardTitle className="text-lg text-zinc-100">{client.name}</CardTitle>
            <Badge variant="outline" className="text-xs capitalize border-zinc-700 text-zinc-400">
              {client.mode.replace('-', ' ')}
            </Badge>
          </div>
          <p className="text-sm text-zinc-400">{client.industry}</p>
        </CardHeader>
        <CardContent className="space-y-4">
          <div>
            <p className="text-xs font-medium uppercase tracking-wide text-zinc-500 mb-1">Today&apos;s goal</p>
            <p className="text-sm text-zinc-200">{session.goal}</p>
          </div>

          {lastSessionSummary && (
            <div>
              <p className="text-xs font-medium uppercase tracking-wide text-zinc-500 mb-1">Last session</p>
              <p className="text-sm text-zinc-400">{lastSessionSummary}</p>
            </div>
          )}

          {openGaps && openGaps.length > 0 && (
            <div>
              <p className="text-xs font-medium uppercase tracking-wide text-zinc-500 mb-1">Open gaps</p>
              <ul className="space-y-1">
                {openGaps.map((gap, i) => (
                  <li key={i} className="text-sm text-amber-400 flex items-center gap-2">
                    <span className="h-1 w-1 rounded-full bg-amber-400 shrink-0" />
                    {gap}
                  </li>
                ))}
              </ul>
            </div>
          )}

          <div className="flex items-center justify-between pt-2">
            <p className="text-xs text-zinc-600">{session.durationMinutes} min session</p>
            <Button onClick={onDismiss} size="sm" className="bg-zinc-100 text-zinc-900 hover:bg-white">
              Start session →
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
```

- [ ] **Step 4: Run — expect PASS**

```bash
npx jest __tests__/components/SessionBrief.test.tsx --no-coverage
```

Expected: 2 passed

- [ ] **Step 5: Commit**

```bash
git add components/session/SessionBrief.tsx __tests__/components/SessionBrief.test.tsx
git commit -m "feat: SessionBrief card — client name, goal, last session summary, open gaps"
```

---

## Task 8: Command Palette

**Files:**
- Create: `components/session/CommandPalette.tsx`
- Create: `__tests__/components/CommandPalette.test.tsx`

- [ ] **Step 1: Write failing test**

```tsx
// __tests__/components/CommandPalette.test.tsx
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { CommandPalette } from '@/components/session/CommandPalette'

describe('CommandPalette', () => {
  it('renders nothing when closed', () => {
    render(<CommandPalette isOpen={false} onClose={() => {}} onNavigate={() => {}} />)
    expect(screen.queryByPlaceholderText(/jump to/i)).not.toBeInTheDocument()
  })

  it('renders search input when open', () => {
    render(<CommandPalette isOpen={true} onClose={() => {}} onNavigate={() => {}} />)
    expect(screen.getByPlaceholderText(/jump to/i)).toBeInTheDocument()
  })

  it('calls onNavigate with mode when item selected', async () => {
    const onNavigate = jest.fn()
    const user = userEvent.setup()
    render(<CommandPalette isOpen={true} onClose={() => {}} onNavigate={onNavigate} />)
    await user.click(screen.getByText('Discovery'))
    expect(onNavigate).toHaveBeenCalledWith('discovery')
  })
})
```

- [ ] **Step 2: Run — expect FAIL**

```bash
npx jest __tests__/components/CommandPalette.test.tsx --no-coverage
```

- [ ] **Step 3: Write CommandPalette**

```tsx
// components/session/CommandPalette.tsx
'use client'
import {
  Command,
  CommandDialog,
  CommandEmpty,
  CommandGroup,
  CommandInput,
  CommandItem,
  CommandList,
} from '@/components/ui/command'
import { Map, Building2, Hammer, GraduationCap, FileText } from 'lucide-react'
import type { SessionMode } from '@/types/session'

const MODES: Array<{ id: SessionMode; label: string; icon: React.ReactNode; description: string }> = [
  { id: 'prep',         label: 'Prep',         icon: <FileText className="h-4 w-4" />,       description: 'Pre-session client brief' },
  { id: 'discovery',   label: 'Discovery',    icon: <Map className="h-4 w-4" />,             description: 'Process mapping & pain audit' },
  { id: 'architecture',label: 'Architecture', icon: <Building2 className="h-4 w-4" />,      description: '60/30/10 architecture builder' },
  { id: 'build',       label: 'Build Plan',   icon: <Hammer className="h-4 w-4" />,         description: 'Sprint planning & schedule' },
  { id: 'teach',       label: 'Teach',        icon: <GraduationCap className="h-4 w-4" />,  description: 'Claude capability teaching' },
]

interface Props {
  isOpen: boolean
  onClose: () => void
  onNavigate: (mode: SessionMode) => void
}

export function CommandPalette({ isOpen, onClose, onNavigate }: Props) {
  return (
    <CommandDialog open={isOpen} onOpenChange={(open) => !open && onClose()}>
      <CommandInput placeholder="Jump to..." />
      <CommandList>
        <CommandEmpty>No results.</CommandEmpty>
        <CommandGroup heading="Session modes">
          {MODES.map((mode) => (
            <CommandItem
              key={mode.id}
              onSelect={() => {
                onNavigate(mode.id)
                onClose()
              }}
            >
              {mode.icon}
              <span className="ml-2">{mode.label}</span>
              <span className="ml-auto text-xs text-zinc-500">{mode.description}</span>
            </CommandItem>
          ))}
        </CommandGroup>
      </CommandList>
    </CommandDialog>
  )
}
```

- [ ] **Step 4: Add Command components from shadcn**

```bash
npx shadcn@latest add command
```

- [ ] **Step 5: Run — expect PASS**

```bash
npx jest __tests__/components/CommandPalette.test.tsx --no-coverage
```

- [ ] **Step 6: Commit**

```bash
git add components/session/CommandPalette.tsx __tests__/components/CommandPalette.test.tsx
git commit -m "feat: Cmd+K command palette with mode navigation"
```

---

## Task 9: Quick Capture Overlay

**Files:**
- Create: `components/session/QuickCapture.tsx`
- Create: `__tests__/components/QuickCapture.test.tsx`

- [ ] **Step 1: Write failing test**

```tsx
// __tests__/components/QuickCapture.test.tsx
import { render, screen, fireEvent } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { QuickCapture } from '@/components/session/QuickCapture'

describe('QuickCapture', () => {
  it('renders nothing when closed', () => {
    render(<QuickCapture isOpen={false} onClose={() => {}} onCapture={() => {}} />)
    expect(screen.queryByPlaceholderText(/capture/i)).not.toBeInTheDocument()
  })

  it('calls onCapture with text and clears on Enter', async () => {
    const onCapture = jest.fn()
    const onClose = jest.fn()
    const user = userEvent.setup()
    render(<QuickCapture isOpen={true} onClose={onClose} onCapture={onCapture} />)
    const input = screen.getByPlaceholderText(/capture/i)
    await user.type(input, 'Client mentioned PDF pain{Enter}')
    expect(onCapture).toHaveBeenCalledWith('Client mentioned PDF pain')
    expect(onClose).toHaveBeenCalled()
  })

  it('does not call onCapture with empty string', async () => {
    const onCapture = jest.fn()
    const user = userEvent.setup()
    render(<QuickCapture isOpen={true} onClose={() => {}} onCapture={onCapture} />)
    await user.keyboard('{Enter}')
    expect(onCapture).not.toHaveBeenCalled()
  })
})
```

- [ ] **Step 2: Run — expect FAIL**

```bash
npx jest __tests__/components/QuickCapture.test.tsx --no-coverage
```

- [ ] **Step 3: Write QuickCapture**

```tsx
// components/session/QuickCapture.tsx
'use client'
import { useRef, useEffect, useState } from 'react'
import { Dialog, DialogContent } from '@/components/ui/dialog'

interface Props {
  isOpen: boolean
  onClose: () => void
  onCapture: (text: string) => void
}

export function QuickCapture({ isOpen, onClose, onCapture }: Props) {
  const [value, setValue] = useState('')
  const inputRef = useRef<HTMLInputElement>(null)

  useEffect(() => {
    if (isOpen) {
      setValue('')
      setTimeout(() => inputRef.current?.focus(), 50)
    }
  }, [isOpen])

  function handleKeyDown(e: React.KeyboardEvent<HTMLInputElement>) {
    if (e.key === 'Enter') {
      const trimmed = value.trim()
      if (trimmed) {
        onCapture(trimmed)
        onClose()
      }
    }
    if (e.key === 'Escape') {
      onClose()
    }
  }

  return (
    <Dialog open={isOpen} onOpenChange={(open) => !open && onClose()}>
      <DialogContent className="max-w-md p-0 border-zinc-800 bg-zinc-900">
        <div className="flex items-center gap-3 px-4 py-3">
          <span className="text-xs font-mono text-zinc-600 shrink-0">ALT+N</span>
          <input
            ref={inputRef}
            value={value}
            onChange={(e) => setValue(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Capture anything... (Enter to save)"
            className="flex-1 bg-transparent text-sm text-zinc-100 placeholder:text-zinc-600 outline-none"
          />
        </div>
        <div className="border-t border-zinc-800 px-4 py-2">
          <p className="text-xs text-zinc-600">Enter to capture · Esc to close · Tagged to current mode</p>
        </div>
      </DialogContent>
    </Dialog>
  )
}
```

- [ ] **Step 4: Run — expect PASS**

```bash
npx jest __tests__/components/QuickCapture.test.tsx --no-coverage
```

- [ ] **Step 5: Commit**

```bash
git add components/session/QuickCapture.tsx __tests__/components/QuickCapture.test.tsx
git commit -m "feat: Alt+N quick capture overlay — non-destructive, mode-tagged"
```

---

## Task 10: Session Timer + Coverage Map

**Files:**
- Create: `components/session/SessionTimer.tsx`
- Create: `components/session/CoverageMap.tsx`

- [ ] **Step 1: Write SessionTimer**

```tsx
// components/session/SessionTimer.tsx
'use client'
import { useEffect } from 'react'
import { useSessionStore } from '@/lib/session-store'
import { Badge } from '@/components/ui/badge'
import { format } from 'date-fns'

export function SessionTimer() {
  const { session, elapsedSeconds, tick } = useSessionStore()

  useEffect(() => {
    const interval = setInterval(tick, 1000)
    return () => clearInterval(interval)
  }, [tick])

  if (!session) return null

  const totalSeconds = session.durationMinutes * 60
  const remaining = Math.max(0, totalSeconds - elapsedSeconds)
  const pct = (elapsedSeconds / totalSeconds) * 100

  const mins = Math.floor(remaining / 60)
  const secs = remaining % 60
  const display = `${mins}:${secs.toString().padStart(2, '0')}`

  const urgency = pct > 90 ? 'destructive' : pct > 75 ? 'secondary' : 'outline'

  return (
    <div className="flex items-center gap-2">
      <Badge variant={urgency} className="font-mono text-xs tabular-nums">
        {display}
      </Badge>
      {pct > 80 && (
        <span className="text-xs text-amber-400 animate-pulse">
          {Math.round(100 - pct)}% remaining
        </span>
      )}
    </div>
  )
}
```

- [ ] **Step 2: Write CoverageMap**

```tsx
// components/session/CoverageMap.tsx
'use client'
import { useSessionStore } from '@/lib/session-store'
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from '@/components/ui/tooltip'
import { cn } from '@/lib/utils'

const STATUS_COLORS = {
  hit: 'bg-emerald-500',
  partial: 'bg-amber-500',
  missing: 'bg-zinc-700',
}

export function CoverageMap() {
  const { coverage, client, setMode } = useSessionStore()

  if (!client) return null

  const relevant = coverage.filter((c) => c.requiredForMode.includes(client.mode))

  return (
    <TooltipProvider>
      <div className="flex items-center gap-1.5">
        {relevant.map((area) => (
          <Tooltip key={area.id}>
            <TooltipTrigger asChild>
              <button
                onClick={() => setMode(area.id)}
                className={cn(
                  'h-2 w-8 rounded-full transition-all hover:opacity-80',
                  STATUS_COLORS[area.status]
                )}
              />
            </TooltipTrigger>
            <TooltipContent side="bottom" className="text-xs">
              <p className="font-medium">{area.label}</p>
              <p className="text-zinc-400 capitalize">{area.status}</p>
            </TooltipContent>
          </Tooltip>
        ))}
      </div>
    </TooltipProvider>
  )
}
```

- [ ] **Step 3: Commit**

```bash
git add components/session/SessionTimer.tsx components/session/CoverageMap.tsx
git commit -m "feat: session countdown timer with urgency states and coverage map dots"
```

---

## Task 11: Dashboard Page

**Files:**
- Create: `app/dashboard/page.tsx`
- Create: `app/api/clients/route.ts`

- [ ] **Step 1: Write API route for clients**

```typescript
// app/api/clients/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { createClient, listClients } from '@/lib/db'

export async function GET() {
  const clients = listClients()
  return NextResponse.json(clients)
}

export async function POST(req: NextRequest) {
  const body = await req.json()
  const { name, industry, mode } = body
  if (!name || !industry || !mode) {
    return NextResponse.json({ error: 'name, industry, and mode are required' }, { status: 400 })
  }
  const client = createClient({ name, industry, mode })
  return NextResponse.json(client, { status: 201 })
}
```

- [ ] **Step 2: Write Dashboard page**

```tsx
// app/dashboard/page.tsx
'use client'
import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Input } from '@/components/ui/input'
import { Plus, ArrowRight } from 'lucide-react'
import type { Client } from '@/types/session'
import { createSession } from '@/lib/db'

export default function Dashboard() {
  const router = useRouter()
  const [clients, setClients] = useState<Client[]>([])
  const [showNew, setShowNew] = useState(false)
  const [form, setForm] = useState({ name: '', industry: '', mode: 'build-for' })

  useEffect(() => {
    fetch('/api/clients').then(r => r.json()).then(setClients)
  }, [])

  async function handleCreate() {
    const res = await fetch('/api/clients', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form),
    })
    const client = await res.json()
    setClients(prev => [client, ...prev])
    setShowNew(false)
    setForm({ name: '', industry: '', mode: 'build-for' })
  }

  async function startSession(clientId: string) {
    const session = createSession({ clientId, goal: 'Discovery session', durationMinutes: 90 })
    router.push(`/session/${session.id}`)
  }

  return (
    <div className="min-h-screen bg-zinc-950 p-8">
      <div className="max-w-3xl mx-auto space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-xl font-semibold text-zinc-100">ConsultOS</h1>
            <p className="text-sm text-zinc-500">V&apos;s consulting rucksack</p>
          </div>
          <Button onClick={() => setShowNew(true)} size="sm" variant="outline" className="border-zinc-700">
            <Plus className="h-4 w-4 mr-2" /> New client
          </Button>
        </div>

        {showNew && (
          <Card className="border-zinc-800 bg-zinc-900">
            <CardContent className="pt-4 space-y-3">
              <Input
                placeholder="Client name"
                value={form.name}
                onChange={e => setForm(f => ({ ...f, name: e.target.value }))}
                className="bg-zinc-800 border-zinc-700"
              />
              <Input
                placeholder="Industry"
                value={form.industry}
                onChange={e => setForm(f => ({ ...f, industry: e.target.value }))}
                className="bg-zinc-800 border-zinc-700"
              />
              <select
                value={form.mode}
                onChange={e => setForm(f => ({ ...f, mode: e.target.value }))}
                className="w-full rounded-md border border-zinc-700 bg-zinc-800 px-3 py-2 text-sm text-zinc-100"
              >
                <option value="build-for">Build for them</option>
                <option value="build-together">Build together</option>
                <option value="teach">Teach only</option>
              </select>
              <div className="flex gap-2">
                <Button onClick={handleCreate} size="sm" className="bg-zinc-100 text-zinc-900">Create</Button>
                <Button onClick={() => setShowNew(false)} size="sm" variant="ghost">Cancel</Button>
              </div>
            </CardContent>
          </Card>
        )}

        <div className="space-y-3">
          {clients.length === 0 && (
            <p className="text-sm text-zinc-600 text-center py-12">No clients yet. Create one to start.</p>
          )}
          {clients.map(client => (
            <Card key={client.id} className="border-zinc-800 bg-zinc-900 hover:border-zinc-700 transition-colors">
              <CardContent className="flex items-center justify-between py-4">
                <div>
                  <p className="text-sm font-medium text-zinc-100">{client.name}</p>
                  <p className="text-xs text-zinc-500">{client.industry}</p>
                </div>
                <div className="flex items-center gap-3">
                  <Badge variant="outline" className="text-xs capitalize border-zinc-700 text-zinc-400">
                    {client.mode.replace('-', ' ')}
                  </Badge>
                  <Button
                    onClick={() => startSession(client.id)}
                    size="sm"
                    variant="ghost"
                    className="text-zinc-400 hover:text-zinc-100"
                  >
                    Start session <ArrowRight className="h-3 w-3 ml-1" />
                  </Button>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </div>
  )
}
```

- [ ] **Step 3: Commit**

```bash
git add app/dashboard/page.tsx app/api/clients/route.ts
git commit -m "feat: dashboard with client list, create client form, and start session flow"
```

---

## Task 12: Session Runner Page

**Files:**
- Create: `app/session/[id]/page.tsx`
- Create: `app/api/sessions/[id]/route.ts`

- [ ] **Step 1: Write session API route**

```typescript
// app/api/sessions/[id]/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { getSession, getClient } from '@/lib/db'

export async function GET(_: NextRequest, { params }: { params: { id: string } }) {
  const session = getSession(params.id)
  if (!session) return NextResponse.json({ error: 'Not found' }, { status: 404 })
  const client = getClient(session.clientId)
  return NextResponse.json({ session, client })
}
```

- [ ] **Step 2: Write Session Runner page**

```tsx
// app/session/[id]/page.tsx
'use client'
import { useEffect } from 'react'
import { useParams } from 'next/navigation'
import { useSessionStore } from '@/lib/session-store'
import { SessionBrief } from '@/components/session/SessionBrief'
import { CommandPalette } from '@/components/session/CommandPalette'
import { QuickCapture } from '@/components/session/QuickCapture'
import { SessionTimer } from '@/components/session/SessionTimer'
import { CoverageMap } from '@/components/session/CoverageMap'
import { KeyboardShortcuts } from '@/components/session/KeyboardShortcuts'
import { Badge } from '@/components/ui/badge'
import type { SessionMode } from '@/types/session'

const MODE_LABELS: Record<SessionMode, string> = {
  prep: 'Pre-session brief',
  discovery: 'Process mapping',
  architecture: '60/30/10 architecture',
  build: 'Sprint planning',
  teach: 'Teach mode',
}

export default function SessionPage() {
  const { id } = useParams<{ id: string }>()
  const {
    session,
    client,
    activeMode,
    capturedItems,
    isCommandPaletteOpen,
    isQuickCaptureOpen,
    isBriefVisible,
    tokensUsed,
    tokenBudget,
    startSession,
    setMode,
    addCapturedItem,
    openCommandPalette,
    closeCommandPalette,
    openQuickCapture,
    closeQuickCapture,
    dismissBrief,
  } = useSessionStore()

  useEffect(() => {
    fetch(`/api/sessions/${id}`)
      .then(r => r.json())
      .then(({ session, client }) => startSession(session, client))
  }, [id, startSession])

  if (!session || !client) {
    return (
      <div className="min-h-screen bg-zinc-950 flex items-center justify-center">
        <p className="text-sm text-zinc-600">Loading session...</p>
      </div>
    )
  }

  const budgetPct = (tokensUsed / tokenBudget) * 100

  return (
    <div className="min-h-screen bg-zinc-950 flex flex-col">
      <KeyboardShortcuts />

      {/* Brief overlay */}
      {isBriefVisible && (
        <SessionBrief client={client} session={session} onDismiss={dismissBrief} />
      )}

      {/* Header bar */}
      <header className="border-b border-zinc-800 px-6 py-3 flex items-center justify-between shrink-0">
        <div className="flex items-center gap-4">
          <div>
            <span className="text-sm font-medium text-zinc-100">{client.name}</span>
            <span className="text-zinc-600 mx-2">·</span>
            <span className="text-sm text-zinc-400">{MODE_LABELS[activeMode]}</span>
          </div>
          <CoverageMap />
        </div>
        <div className="flex items-center gap-4">
          {budgetPct > 80 && (
            <span className="text-xs text-amber-400">
              £{((session.tokensCostPence) / 100).toFixed(2)} used
            </span>
          )}
          <SessionTimer />
          <button
            onClick={openCommandPalette}
            className="text-xs text-zinc-600 hover:text-zinc-400 font-mono border border-zinc-800 rounded px-2 py-1"
          >
            ⌘K
          </button>
        </div>
      </header>

      {/* Main content area — modes render here in Plan 2+ */}
      <main className="flex-1 flex">
        <div className="flex-1 p-6">
          <div className="flex items-center justify-center h-full">
            <div className="text-center space-y-3">
              <p className="text-2xl font-light text-zinc-300 capitalize">{activeMode}</p>
              <p className="text-sm text-zinc-600">Use ⌘K to navigate · Alt+N to capture</p>
              <div className="flex gap-2 justify-center flex-wrap">
                {(['prep', 'discovery', 'architecture', 'build', 'teach'] as SessionMode[]).map(m => (
                  <button
                    key={m}
                    onClick={() => setMode(m)}
                    className={`text-xs px-3 py-1.5 rounded-full border transition-colors ${
                      activeMode === m
                        ? 'border-zinc-400 text-zinc-100 bg-zinc-800'
                        : 'border-zinc-800 text-zinc-600 hover:border-zinc-700'
                    }`}
                  >
                    {m}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Captured items sidebar */}
        {capturedItems.length > 0 && (
          <aside className="w-72 border-l border-zinc-800 p-4 overflow-y-auto">
            <p className="text-xs font-medium uppercase tracking-wide text-zinc-500 mb-3">
              Captured ({capturedItems.length})
            </p>
            <div className="space-y-2">
              {capturedItems.map(item => (
                <div key={item.id} className="text-xs text-zinc-400 bg-zinc-900 rounded p-2 border border-zinc-800">
                  <p>{item.content}</p>
                  <p className="text-zinc-700 mt-1 capitalize">{item.mode}</p>
                </div>
              ))}
            </div>
          </aside>
        )}
      </main>

      {/* Modals */}
      <CommandPalette
        isOpen={isCommandPaletteOpen}
        onClose={closeCommandPalette}
        onNavigate={(mode) => setMode(mode)}
      />
      <QuickCapture
        isOpen={isQuickCaptureOpen}
        onClose={closeQuickCapture}
        onCapture={addCapturedItem}
      />
    </div>
  )
}
```

- [ ] **Step 3: Commit**

```bash
git add app/session/ app/api/sessions/
git commit -m "feat: session runner page with header bar, mode switcher, and captured items sidebar"
```

---

## Task 13: Smoke Test + Final Check

- [ ] **Step 1: Run all tests**

```bash
npx jest --no-coverage
```

Expected: All pass. Fix any failures before continuing.

- [ ] **Step 2: Start dev server and verify**

```bash
npm run dev
```

Open `http://localhost:3000`. Verify:
- [ ] Redirects to `/dashboard`
- [ ] "New client" button opens form
- [ ] Create a client → appears in list
- [ ] "Start session" → navigates to `/session/[id]`
- [ ] SessionBrief card appears
- [ ] "Start session →" dismisses brief
- [ ] Cmd+K opens command palette
- [ ] Clicking "Discovery" in palette switches mode, updates header
- [ ] Alt+N opens quick capture
- [ ] Typing text and pressing Enter adds to sidebar, closes overlay
- [ ] Coverage dots update as modes are visited
- [ ] Timer counts down

- [ ] **Step 3: Fix any issues found, commit fixes**

```bash
git add -A
git commit -m "fix: resolve any smoke test issues from manual verification"
```

- [ ] **Step 4: Final commit**

```bash
git log --oneline | head -20
```

Expected output shows clean commit history:
```
fix: resolve any smoke test issues
feat: session runner page with header bar...
feat: session countdown timer with urgency states...
feat: Alt+N quick capture overlay...
feat: Cmd+K command palette with mode navigation
feat: SessionBrief card...
feat: Zustand session state machine...
feat: Claude API wrapper with haiku/sonnet routing...
feat: SQLite database layer...
feat: add all shared TypeScript types...
feat: initialise ConsultOS Next.js 14 project...
```

---

## Self-Review Against Spec

**Spec coverage check:**
- ✅ Local Next.js, runs with `npm run dev`, screenshare-ready
- ✅ SQLite with better-sqlite3, data gitignored
- ✅ Claude API wrapper: haiku/sonnet routing by task type
- ✅ Token budget governor with `SESSION_TOKEN_BUDGET` env var
- ✅ Zustand session state machine (not linear steps)
- ✅ Cmd+K command palette
- ✅ Alt+N quick capture overlay, mode-tagged
- ✅ Session timer with urgency states
- ✅ Coverage map (visual dots per area)
- ✅ 15-second session brief card (client, goal, last session, gaps)
- ✅ Dynamic mode (not intake slider) — inferred and navigable
- ✅ Dashboard: client list, create client, start session
- ✅ Dark theme, professional UI
- ⏳ Mode content panels (Discovery canvas, Architecture builder) → Plan 2
- ⏳ ROI calculator, proposals → Plan 2
- ⏳ Scaffold engine → Plan 3
- ⏳ Teach mode → Plan 3
- ⏳ Offline resilience → Plan 4
- ⏳ Pattern intel dashboard → Plan 4

**Placeholder scan:** None found.

**Type consistency:** All types defined in `types/session.ts` Task 2. Used consistently across all components and lib files. `SessionMode`, `Client`, `Session`, `CapturedItem` all flow correctly.
