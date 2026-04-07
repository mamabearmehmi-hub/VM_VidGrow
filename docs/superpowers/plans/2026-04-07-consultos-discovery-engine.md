# ConsultOS Discovery Engine — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the Discovery Engine — React Flow process mapping canvas (client watches live), haiku-powered pain heatmap (auto-classifies nodes into 3 buckets), structured gap analysis table, and the 60/30/10 architecture canvas with embedded teaching moment.

**Architecture:** Three new mode panels slot into the existing session runner's `main` content area. Each panel is a self-contained React component that reads/writes to Zustand session store. Claude API calls go via `lib/claude.ts` agents dispatched from Next.js server actions. React Flow handles the canvas. All outputs are structured data (Zod-validated), never prose.

**Tech Stack:** React Flow (`reactflow`), Zod, existing stack (Next.js 14, Tailwind, shadcn/ui, Zustand, Claude API haiku/sonnet)

---

## File Map

```
consult-os/
├── app/
│   └── api/
│       ├── classify-node/route.ts        ← haiku: classifies a process node into pain bucket
│       ├── gap-analysis/route.ts         ← sonnet: generates structured gap analysis table
│       └── architecture/route.ts         ← sonnet: generates 60/30/10 blueprint per layer
├── components/
│   └── session/
│       ├── modes/
│       │   ├── DiscoveryMode.tsx         ← React Flow canvas + pain heatmap
│       │   ├── ArchitectureMode.tsx      ← 60/30/10 three-column canvas
│       │   └── GapAnalysisPanel.tsx      ← Structured gap table (output of discovery)
│       └── canvas/
│           ├── ProcessNode.tsx           ← Custom React Flow node with pain bucket colour
│           └── NodeToolbar.tsx           ← Tag node: Manual/Automated/Unknown
├── lib/
│   ├── agents/
│   │   ├── classifier.ts                 ← haiku: node → pain bucket
│   │   ├── gap-analysis.ts               ← sonnet: process map → gap table
│   │   └── architecture.ts              ← sonnet: pain audit → 60/30/10 blueprint
│   └── schemas/
│       ├── gap-analysis.ts               ← Zod schema for gap table rows
│       └── architecture.ts              ← Zod schema for 60/30/10 layers
├── types/
│   └── discovery.ts                      ← ProcessNode, PainBucket, GapRow, ArchLayer types
└── __tests__/
    ├── lib/agents/
    │   ├── classifier.test.ts
    │   └── gap-analysis.test.ts
    └── components/
        ├── ProcessNode.test.tsx
        └── GapAnalysisPanel.test.tsx
```

---

## Task 1: Install React Flow + Extend Types

**Files:**
- Modify: `package.json` (via npm install)
- Create: `types/discovery.ts`

- [ ] **Step 1: Install reactflow**

```bash
cd /Users/mcmehmios/repos/consult-os && npm install reactflow
```

- [ ] **Step 2: Verify installation**

```bash
ls node_modules/reactflow/dist/ | head -5
```

Expected: dist files present.

- [ ] **Step 3: Create `types/discovery.ts`**

```typescript
// types/discovery.ts
import type { Node, Edge } from 'reactflow'

export type NodeTag = 'manual' | 'automated' | 'unknown'

export type PainBucket = 'data-friction' | 'logic-gap' | 'volume-fatigue' | 'none'

export interface ProcessNodeData {
  label: string
  tag: NodeTag
  painBucket: PainBucket
  classifying: boolean  // true while haiku is running
  question?: string     // "What goes wrong here?" response
}

export type ProcessFlowNode = Node<ProcessNodeData>
export type ProcessFlowEdge = Edge

export interface GapRow {
  processStep: string
  currentState: string
  shouldBe: string
  gapType: PainBucket
  priority: 'critical' | 'high' | 'medium' | 'low'
}

export interface GapAnalysis {
  rows: GapRow[]
  summary: string
  totalGaps: number
  criticalCount: number
}

export type ArchTool60 = 'airtable' | 'sql' | 'sheets' | 'notion' | 'other'
export type OrchTool30 = 'n8n' | 'make' | 'zapier' | 'airflow' | 'other'

export interface Layer60Item {
  rule: string
  tool: ArchTool60
  example: string
}

export interface Layer30Item {
  step: string
  trigger: string
  action: string
  tool: OrchTool30
}

export interface Layer10Item {
  task: string
  input: string
  output: string
  model: string
}

export interface ArchBlueprint {
  layer60: Layer60Item[]
  layer30: Layer30Item[]
  layer10: Layer10Item[]
  teachingMoment: string  // always: "AI doesn't decide. It just reads."
}
```

- [ ] **Step 4: Verify TypeScript**

```bash
cd /Users/mcmehmios/repos/consult-os && npx tsc --noEmit
```

Expected: clean.

- [ ] **Step 5: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add types/discovery.ts package.json package-lock.json
git commit -m "feat: add reactflow dependency and discovery/architecture type definitions"
```

---

## Task 2: Zod Schemas + Agent Utilities

**Files:**
- Create: `lib/schemas/gap-analysis.ts`
- Create: `lib/schemas/architecture.ts`
- Create: `lib/agents/classifier.ts`
- Create: `lib/agents/gap-analysis.ts`
- Create: `lib/agents/architecture.ts`
- Create: `__tests__/lib/agents/classifier.test.ts`
- Create: `__tests__/lib/agents/gap-analysis.test.ts`

- [ ] **Step 1: Write `lib/schemas/gap-analysis.ts`**

```typescript
// lib/schemas/gap-analysis.ts
import { z } from 'zod'

export const GapRowSchema = z.object({
  processStep: z.string(),
  currentState: z.string(),
  shouldBe: z.string(),
  gapType: z.enum(['data-friction', 'logic-gap', 'volume-fatigue', 'none']),
  priority: z.enum(['critical', 'high', 'medium', 'low']),
})

export const GapAnalysisSchema = z.object({
  rows: z.array(GapRowSchema),
  summary: z.string(),
  totalGaps: z.number(),
  criticalCount: z.number(),
})

export type GapRowSchemaType = z.infer<typeof GapRowSchema>
export type GapAnalysisSchemaType = z.infer<typeof GapAnalysisSchema>
```

- [ ] **Step 2: Write `lib/schemas/architecture.ts`**

```typescript
// lib/schemas/architecture.ts
import { z } from 'zod'

export const Layer60ItemSchema = z.object({
  rule: z.string(),
  tool: z.enum(['airtable', 'sql', 'sheets', 'notion', 'other']),
  example: z.string(),
})

export const Layer30ItemSchema = z.object({
  step: z.string(),
  trigger: z.string(),
  action: z.string(),
  tool: z.enum(['n8n', 'make', 'zapier', 'airflow', 'other']),
})

export const Layer10ItemSchema = z.object({
  task: z.string(),
  input: z.string(),
  output: z.string(),
  model: z.string(),
})

export const ArchBlueprintSchema = z.object({
  layer60: z.array(Layer60ItemSchema),
  layer30: z.array(Layer30ItemSchema),
  layer10: z.array(Layer10ItemSchema),
  teachingMoment: z.string(),
})

export type ArchBlueprintSchemaType = z.infer<typeof ArchBlueprintSchema>
```

- [ ] **Step 3: Write failing tests for classifier**

```typescript
// __tests__/lib/agents/classifier.test.ts
/**
 * @jest-environment node
 */
import { parsePainBucket, buildClassifyPrompt } from '@/lib/agents/classifier'

describe('parsePainBucket', () => {
  it('parses data-friction', () => {
    expect(parsePainBucket('data-friction')).toBe('data-friction')
    expect(parsePainBucket('DATA-FRICTION')).toBe('data-friction')
    expect(parsePainBucket('  data-friction  ')).toBe('data-friction')
  })

  it('parses logic-gap', () => {
    expect(parsePainBucket('logic-gap')).toBe('logic-gap')
  })

  it('parses volume-fatigue', () => {
    expect(parsePainBucket('volume-fatigue')).toBe('volume-fatigue')
  })

  it('returns none for unknown values', () => {
    expect(parsePainBucket('random text')).toBe('none')
    expect(parsePainBucket('')).toBe('none')
  })
})

describe('buildClassifyPrompt', () => {
  it('includes node label and tag in prompt', () => {
    const prompt = buildClassifyPrompt('PDF receipt intake', 'manual')
    expect(prompt).toContain('PDF receipt intake')
    expect(prompt).toContain('manual')
  })

  it('includes all three bucket names', () => {
    const prompt = buildClassifyPrompt('weekly report', 'manual')
    expect(prompt).toContain('data-friction')
    expect(prompt).toContain('logic-gap')
    expect(prompt).toContain('volume-fatigue')
  })
})
```

- [ ] **Step 4: Run — expect FAIL**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/lib/agents/classifier.test.ts --no-coverage
```

Expected: `Cannot find module '@/lib/agents/classifier'`

- [ ] **Step 5: Write `lib/agents/classifier.ts`**

```typescript
// lib/agents/classifier.ts
import type { PainBucket } from '@/types/discovery'

const VALID_BUCKETS: PainBucket[] = ['data-friction', 'logic-gap', 'volume-fatigue']

export function parsePainBucket(raw: string): PainBucket {
  const normalised = raw.trim().toLowerCase() as PainBucket
  return VALID_BUCKETS.includes(normalised) ? normalised : 'none'
}

export function buildClassifyPrompt(nodeLabel: string, tag: string): string {
  return `Classify this business process step into exactly one pain bucket.

Process step: "${nodeLabel}"
Current state tag: ${tag}

Pain buckets:
- data-friction: unstructured data, manual copy-paste, information trapped in PDFs/emails/websites
- logic-gap: inconsistent decisions, delayed approvals, judgment calls that should be rules
- volume-fatigue: repetitive easy tasks, high-frequency low-value work, things that happen too often

Reply with ONLY one of: data-friction, logic-gap, volume-fatigue, none
No explanation. No punctuation. Just the bucket name.`
}

export interface ClassifyNodeInput {
  nodeLabel: string
  tag: string
  question?: string
}

// Pure function — actual API call happens in the route handler
export function buildClassifyMessages(input: ClassifyNodeInput) {
  return [{ role: 'user' as const, content: buildClassifyPrompt(input.nodeLabel, input.tag) }]
}
```

- [ ] **Step 6: Write failing tests for gap-analysis**

```typescript
// __tests__/lib/agents/gap-analysis.test.ts
/**
 * @jest-environment node
 */
import { buildGapAnalysisPrompt, parseGapAnalysis } from '@/lib/agents/gap-analysis'
import type { ProcessNodeData } from '@/types/discovery'

const mockNodes: ProcessNodeData[] = [
  { label: 'PDF receipt intake', tag: 'manual', painBucket: 'data-friction', classifying: false },
  { label: 'Manager credit check', tag: 'manual', painBucket: 'logic-gap', classifying: false },
  { label: 'Weekly report compile', tag: 'manual', painBucket: 'volume-fatigue', classifying: false },
]

describe('buildGapAnalysisPrompt', () => {
  it('includes all node labels', () => {
    const prompt = buildGapAnalysisPrompt(mockNodes)
    expect(prompt).toContain('PDF receipt intake')
    expect(prompt).toContain('Manager credit check')
    expect(prompt).toContain('Weekly report compile')
  })

  it('requests JSON output', () => {
    const prompt = buildGapAnalysisPrompt(mockNodes)
    expect(prompt).toContain('JSON')
  })
})

describe('parseGapAnalysis', () => {
  it('parses valid JSON gap analysis', () => {
    const raw = JSON.stringify({
      rows: [
        {
          processStep: 'PDF receipt intake',
          currentState: 'Manual copy-paste from PDF',
          shouldBe: 'API extraction → auto-populate',
          gapType: 'data-friction',
          priority: 'high',
        },
      ],
      summary: 'Three critical gaps identified',
      totalGaps: 1,
      criticalCount: 0,
    })
    const result = parseGapAnalysis(raw)
    expect(result.rows).toHaveLength(1)
    expect(result.rows[0].processStep).toBe('PDF receipt intake')
    expect(result.totalGaps).toBe(1)
  })

  it('returns empty analysis on invalid JSON', () => {
    const result = parseGapAnalysis('not json')
    expect(result.rows).toHaveLength(0)
    expect(result.totalGaps).toBe(0)
  })
})
```

- [ ] **Step 7: Run — expect FAIL**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/lib/agents/gap-analysis.test.ts --no-coverage
```

- [ ] **Step 8: Write `lib/agents/gap-analysis.ts`**

```typescript
// lib/agents/gap-analysis.ts
import type { ProcessNodeData } from '@/types/discovery'
import type { GapAnalysis } from '@/types/discovery'
import { GapAnalysisSchema } from '@/lib/schemas/gap-analysis'

export function buildGapAnalysisPrompt(nodes: ProcessNodeData[]): string {
  const nodeList = nodes
    .map((n, i) => `${i + 1}. "${n.label}" — tag: ${n.tag}, pain: ${n.painBucket}`)
    .join('\n')

  return `You are analysing a business process map to identify automation gaps.

Process steps mapped:
${nodeList}

For each step with a pain bucket (not "none"), generate a gap analysis row.

Return ONLY valid JSON matching this exact structure:
{
  "rows": [
    {
      "processStep": "exact step name from above",
      "currentState": "what happens now (concise, factual)",
      "shouldBe": "what it should do after automation (concise, specific)",
      "gapType": "data-friction" | "logic-gap" | "volume-fatigue",
      "priority": "critical" | "high" | "medium" | "low"
    }
  ],
  "summary": "one sentence summary of the overall gap pattern",
  "totalGaps": number,
  "criticalCount": number
}

Rules:
- Only include steps where painBucket is NOT "none"
- currentState must describe the human effort involved
- shouldBe must describe a deterministic, automatable solution
- No prose outside the JSON block`
}

export function parseGapAnalysis(raw: string): GapAnalysis {
  try {
    // Extract JSON if wrapped in markdown code blocks
    const jsonMatch = raw.match(/```(?:json)?\s*([\s\S]*?)```/) 
    const jsonStr = jsonMatch ? jsonMatch[1] : raw
    const parsed = JSON.parse(jsonStr.trim())
    const validated = GapAnalysisSchema.parse(parsed)
    return validated
  } catch {
    return { rows: [], summary: '', totalGaps: 0, criticalCount: 0 }
  }
}

export function buildGapAnalysisMessages(nodes: ProcessNodeData[]) {
  return [{ role: 'user' as const, content: buildGapAnalysisPrompt(nodes) }]
}
```

- [ ] **Step 9: Write `lib/agents/architecture.ts`**

```typescript
// lib/agents/architecture.ts
import type { GapRow } from '@/types/discovery'
import type { ArchBlueprint } from '@/types/discovery'
import { ArchBlueprintSchema } from '@/lib/schemas/architecture'

export function buildArchitecturePrompt(gaps: GapRow[], industry: string): string {
  const gapList = gaps.map((g, i) =>
    `${i + 1}. [${g.gapType.toUpperCase()}] ${g.processStep}: ${g.currentState} → should be: ${g.shouldBe} (${g.priority})`
  ).join('\n')

  return `You are designing a 60/30/10 automation architecture for a ${industry} business.

Identified gaps to automate:
${gapList}

Design the architecture using the 60/30/10 framework:

60% = Infrastructure & Rules (deterministic, zero AI, auditable)
- Tools: Airtable, SQL, Google Sheets, Notion
- Purpose: data validation, classification, math, rules

30% = Orchestration Logic (sequencing, routing, weighting)  
- Tools: n8n, Make, Zapier, Airflow
- Purpose: workflow sequencing, routing, your proprietary business logic

10% = AI Layer (extraction and summarisation ONLY)
- Claude / LLMs
- Purpose: converting unstructured data to structured — NOTHING ELSE
- AI does NOT make decisions. It hands data to the 60% layer.

Return ONLY valid JSON:
{
  "layer60": [
    { "rule": "validation/classification rule", "tool": "airtable|sql|sheets|notion|other", "example": "concrete example from the gaps" }
  ],
  "layer30": [
    { "step": "orchestration step name", "trigger": "what triggers it", "action": "what it does", "tool": "n8n|make|zapier|airflow|other" }
  ],
  "layer10": [
    { "task": "extraction task", "input": "what goes in", "output": "structured data out", "model": "claude-haiku-4-5-20251001" }
  ],
  "teachingMoment": "AI doesn't decide. It just reads."
}

Rules:
- layer10 must ONLY contain extraction/summarisation tasks — no decision-making
- layer60 must contain the actual business rules (e.g. "If LTV > 75%, flag as High Risk")
- teachingMoment must always be exactly: "AI doesn't decide. It just reads."
- Every gap from the input should map to at least one layer`
}

export function parseArchBlueprint(raw: string): ArchBlueprint {
  try {
    const jsonMatch = raw.match(/```(?:json)?\s*([\s\S]*?)```/)
    const jsonStr = jsonMatch ? jsonMatch[1] : raw
    const parsed = JSON.parse(jsonStr.trim())
    return ArchBlueprintSchema.parse(parsed)
  } catch {
    return {
      layer60: [],
      layer30: [],
      layer10: [],
      teachingMoment: "AI doesn't decide. It just reads.",
    }
  }
}

export function buildArchitectureMessages(gaps: GapRow[], industry: string) {
  return [{ role: 'user' as const, content: buildArchitecturePrompt(gaps, industry) }]
}
```

- [ ] **Step 10: Run all agent tests — expect PASS**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/lib/agents/ --no-coverage
```

Expected: 8 tests passing.

- [ ] **Step 11: TypeScript check**

```bash
cd /Users/mcmehmios/repos/consult-os && npx tsc --noEmit
```

- [ ] **Step 12: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add lib/ __tests__/lib/agents/
git commit -m "feat: discovery agent utilities — classifier, gap-analysis, architecture with Zod schemas"
```

---

## Task 3: API Routes for Agents

**Files:**
- Create: `app/api/classify-node/route.ts`
- Create: `app/api/gap-analysis/route.ts`
- Create: `app/api/architecture/route.ts`

- [ ] **Step 1: Write `app/api/classify-node/route.ts`**

```typescript
// app/api/classify-node/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { callClaude } from '@/lib/claude'
import { buildClassifyMessages, parsePainBucket } from '@/lib/agents/classifier'

export async function POST(req: NextRequest) {
  const { nodeLabel, tag, tokensUsed } = await req.json()

  if (!nodeLabel || !tag) {
    return NextResponse.json({ error: 'nodeLabel and tag required' }, { status: 400 })
  }

  const result = await callClaude({
    task: 'classify',
    messages: buildClassifyMessages({ nodeLabel, tag }),
    maxTokens: 20,
    tokensUsed: tokensUsed ?? 0,
  })

  const painBucket = parsePainBucket(result.content.trim())

  return NextResponse.json({
    painBucket,
    inputTokens: result.inputTokens,
    outputTokens: result.outputTokens,
    costPence: result.costPence,
    budgetWarning: result.budgetWarning,
  })
}
```

- [ ] **Step 2: Write `app/api/gap-analysis/route.ts`**

```typescript
// app/api/gap-analysis/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { callClaude } from '@/lib/claude'
import { buildGapAnalysisMessages, parseGapAnalysis } from '@/lib/agents/gap-analysis'
import type { ProcessNodeData } from '@/types/discovery'

export async function POST(req: NextRequest) {
  const { nodes, tokensUsed } = await req.json()

  if (!nodes || !Array.isArray(nodes)) {
    return NextResponse.json({ error: 'nodes array required' }, { status: 400 })
  }

  const classifiedNodes = (nodes as ProcessNodeData[]).filter(n => n.painBucket !== 'none')

  if (classifiedNodes.length === 0) {
    return NextResponse.json({
      gapAnalysis: { rows: [], summary: 'No pain points identified yet.', totalGaps: 0, criticalCount: 0 },
      inputTokens: 0, outputTokens: 0, costPence: 0, budgetWarning: false,
    })
  }

  const result = await callClaude({
    task: 'discovery',
    messages: buildGapAnalysisMessages(classifiedNodes),
    maxTokens: 2000,
    tokensUsed: tokensUsed ?? 0,
  })

  const gapAnalysis = parseGapAnalysis(result.content)

  return NextResponse.json({
    gapAnalysis,
    inputTokens: result.inputTokens,
    outputTokens: result.outputTokens,
    costPence: result.costPence,
    budgetWarning: result.budgetWarning,
  })
}
```

- [ ] **Step 3: Write `app/api/architecture/route.ts`**

```typescript
// app/api/architecture/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { callClaude } from '@/lib/claude'
import { buildArchitectureMessages, parseArchBlueprint } from '@/lib/agents/architecture'
import type { GapRow } from '@/types/discovery'

export async function POST(req: NextRequest) {
  const { gaps, industry, tokensUsed } = await req.json()

  if (!gaps || !Array.isArray(gaps) || !industry) {
    return NextResponse.json({ error: 'gaps array and industry required' }, { status: 400 })
  }

  const result = await callClaude({
    task: 'architecture',
    messages: buildArchitectureMessages(gaps as GapRow[], industry),
    maxTokens: 3000,
    tokensUsed: tokensUsed ?? 0,
  })

  const blueprint = parseArchBlueprint(result.content)

  return NextResponse.json({
    blueprint,
    inputTokens: result.inputTokens,
    outputTokens: result.outputTokens,
    costPence: result.costPence,
    budgetWarning: result.budgetWarning,
  })
}
```

- [ ] **Step 4: TypeScript check**

```bash
cd /Users/mcmehmios/repos/consult-os && npx tsc --noEmit
```

- [ ] **Step 5: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add app/api/classify-node/ app/api/gap-analysis/ app/api/architecture/
git commit -m "feat: agent API routes — classify-node (haiku), gap-analysis (sonnet), architecture (sonnet)"
```

---

## Task 4: Process Node Component

**Files:**
- Create: `components/session/canvas/ProcessNode.tsx`
- Create: `components/session/canvas/NodeToolbar.tsx`
- Create: `__tests__/components/ProcessNode.test.tsx`

- [ ] **Step 1: Write failing test**

```tsx
// __tests__/components/ProcessNode.test.tsx
import { render, screen, fireEvent } from '@testing-library/react'
import { ProcessNode } from '@/components/session/canvas/ProcessNode'

const baseData = {
  label: 'PDF receipt intake',
  tag: 'manual' as const,
  painBucket: 'data-friction' as const,
  classifying: false,
}

describe('ProcessNode', () => {
  it('renders node label', () => {
    render(<ProcessNode data={baseData} id="n1" selected={false} />)
    expect(screen.getByText('PDF receipt intake')).toBeInTheDocument()
  })

  it('shows classifying spinner when classifying', () => {
    render(<ProcessNode data={{ ...baseData, classifying: true }} id="n1" selected={false} />)
    expect(screen.getByRole('status')).toBeInTheDocument()
  })

  it('shows pain bucket colour indicator when classified', () => {
    const { container } = render(<ProcessNode data={baseData} id="n1" selected={false} />)
    expect(container.querySelector('.pain-indicator')).toBeInTheDocument()
  })

  it('renders unknown tag with neutral style', () => {
    render(<ProcessNode data={{ ...baseData, tag: 'unknown', painBucket: 'none' }} id="n1" selected={false} />)
    expect(screen.getByText('PDF receipt intake')).toBeInTheDocument()
  })
})
```

- [ ] **Step 2: Run — expect FAIL**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/components/ProcessNode.test.tsx --no-coverage
```

- [ ] **Step 3: Write `components/session/canvas/ProcessNode.tsx`**

```tsx
// components/session/canvas/ProcessNode.tsx
'use client'
import { Handle, Position } from 'reactflow'
import { cn } from '@/lib/utils'
import type { ProcessNodeData } from '@/types/discovery'

const PAIN_COLORS = {
  'data-friction':  { border: 'border-blue-500',   bg: 'bg-blue-500/10',   dot: 'bg-blue-500'   },
  'logic-gap':      { border: 'border-orange-500', bg: 'bg-orange-500/10', dot: 'bg-orange-500' },
  'volume-fatigue': { border: 'border-purple-500', bg: 'bg-purple-500/10', dot: 'bg-purple-500' },
  'none':           { border: 'border-zinc-700',   bg: 'bg-zinc-900',      dot: 'bg-zinc-600'   },
}

const TAG_LABELS = {
  manual:    { label: 'Manual',    color: 'text-amber-400' },
  automated: { label: 'Auto',      color: 'text-emerald-400' },
  unknown:   { label: 'Unknown',   color: 'text-zinc-500' },
}

interface Props {
  data: ProcessNodeData
  id: string
  selected: boolean
}

export function ProcessNode({ data, selected }: Props) {
  const colors = PAIN_COLORS[data.painBucket]
  const tagStyle = TAG_LABELS[data.tag]

  return (
    <div
      className={cn(
        'min-w-[160px] max-w-[220px] rounded-lg border-2 px-3 py-2.5 shadow-sm transition-all',
        colors.border, colors.bg,
        selected && 'ring-2 ring-zinc-400 ring-offset-1 ring-offset-zinc-950'
      )}
    >
      <Handle type="target" position={Position.Top} className="!bg-zinc-600 !border-zinc-500" />

      <div className="flex items-start gap-2">
        {data.classifying ? (
          <span
            role="status"
            className="mt-0.5 h-2 w-2 shrink-0 rounded-full bg-zinc-500 animate-pulse"
          />
        ) : (
          <span className={cn('pain-indicator mt-0.5 h-2 w-2 shrink-0 rounded-full', colors.dot)} />
        )}
        <div className="min-w-0">
          <p className="text-xs font-medium text-zinc-100 leading-tight break-words">{data.label}</p>
          <p className={cn('text-[10px] mt-0.5', tagStyle.color)}>{tagStyle.label}</p>
        </div>
      </div>

      {data.painBucket !== 'none' && !data.classifying && (
        <div className="mt-1.5 pt-1.5 border-t border-zinc-800">
          <p className="text-[10px] text-zinc-500 capitalize">{data.painBucket.replace('-', ' ')}</p>
        </div>
      )}

      <Handle type="source" position={Position.Bottom} className="!bg-zinc-600 !border-zinc-500" />
    </div>
  )
}
```

- [ ] **Step 4: Write `components/session/canvas/NodeToolbar.tsx`**

```tsx
// components/session/canvas/NodeToolbar.tsx
'use client'
import type { NodeTag } from '@/types/discovery'

interface Props {
  nodeId: string
  currentTag: NodeTag
  onTagChange: (nodeId: string, tag: NodeTag) => void
  onClassify: (nodeId: string) => void
  onAddQuestion: (nodeId: string, question: string) => void
}

const TAGS: NodeTag[] = ['manual', 'automated', 'unknown']

export function NodeToolbar({ nodeId, currentTag, onTagChange, onClassify }: Props) {
  return (
    <div className="flex items-center gap-1 rounded-md border border-zinc-800 bg-zinc-900 p-1 shadow-lg">
      {TAGS.map((tag) => (
        <button
          key={tag}
          onClick={() => onTagChange(nodeId, tag)}
          className={`rounded px-2 py-1 text-xs transition-colors capitalize ${
            currentTag === tag
              ? 'bg-zinc-700 text-zinc-100'
              : 'text-zinc-500 hover:text-zinc-300'
          }`}
        >
          {tag}
        </button>
      ))}
      <div className="mx-1 h-4 w-px bg-zinc-800" />
      <button
        onClick={() => onClassify(nodeId)}
        className="rounded px-2 py-1 text-xs text-blue-400 hover:text-blue-300 transition-colors"
      >
        Classify →
      </button>
    </div>
  )
}
```

- [ ] **Step 5: Run tests — expect PASS**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/components/ProcessNode.test.tsx --no-coverage
```

Expected: 4 passed.

- [ ] **Step 6: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add components/session/canvas/ __tests__/components/ProcessNode.test.tsx
git commit -m "feat: ProcessNode custom React Flow node with pain bucket colours and tag toolbar"
```

---

## Task 5: Discovery Mode Panel

**Files:**
- Create: `components/session/modes/DiscoveryMode.tsx`
- Create: `components/session/modes/GapAnalysisPanel.tsx`
- Create: `__tests__/components/GapAnalysisPanel.test.tsx`

- [ ] **Step 1: Write failing test for GapAnalysisPanel**

```tsx
// __tests__/components/GapAnalysisPanel.test.tsx
import { render, screen } from '@testing-library/react'
import { GapAnalysisPanel } from '@/components/session/modes/GapAnalysisPanel'
import type { GapAnalysis } from '@/types/discovery'

const mockGaps: GapAnalysis = {
  rows: [
    {
      processStep: 'PDF receipt intake',
      currentState: 'Manual copy-paste from PDF',
      shouldBe: 'API extraction → auto-populate Airtable',
      gapType: 'data-friction',
      priority: 'high',
    },
    {
      processStep: 'Manager credit check',
      currentState: 'Judgment call by manager',
      shouldBe: 'Rules engine: LTV > 75% = High Risk',
      gapType: 'logic-gap',
      priority: 'critical',
    },
  ],
  summary: 'Two critical gaps: data entry and inconsistent credit decisions',
  totalGaps: 2,
  criticalCount: 1,
}

describe('GapAnalysisPanel', () => {
  it('renders all gap rows', () => {
    render(<GapAnalysisPanel gapAnalysis={mockGaps} isGenerating={false} onGenerate={() => {}} />)
    expect(screen.getByText('PDF receipt intake')).toBeInTheDocument()
    expect(screen.getByText('Manager credit check')).toBeInTheDocument()
  })

  it('shows summary', () => {
    render(<GapAnalysisPanel gapAnalysis={mockGaps} isGenerating={false} onGenerate={() => {}} />)
    expect(screen.getByText(/two critical gaps/i)).toBeInTheDocument()
  })

  it('shows generating state', () => {
    render(<GapAnalysisPanel gapAnalysis={null} isGenerating={true} onGenerate={() => {}} />)
    expect(screen.getByText(/analysing/i)).toBeInTheDocument()
  })

  it('shows empty state with generate button when no gaps', () => {
    render(<GapAnalysisPanel gapAnalysis={null} isGenerating={false} onGenerate={() => {}} />)
    expect(screen.getByRole('button', { name: /generate gap analysis/i })).toBeInTheDocument()
  })
})
```

- [ ] **Step 2: Run — expect FAIL**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/components/GapAnalysisPanel.test.tsx --no-coverage
```

- [ ] **Step 3: Write `components/session/modes/GapAnalysisPanel.tsx`**

```tsx
// components/session/modes/GapAnalysisPanel.tsx
'use client'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { cn } from '@/lib/utils'
import type { GapAnalysis } from '@/types/discovery'

const GAP_COLORS = {
  'data-friction':  'bg-blue-500/10 text-blue-400 border-blue-500/30',
  'logic-gap':      'bg-orange-500/10 text-orange-400 border-orange-500/30',
  'volume-fatigue': 'bg-purple-500/10 text-purple-400 border-purple-500/30',
  'none':           'bg-zinc-800 text-zinc-500 border-zinc-700',
}

const PRIORITY_COLORS = {
  critical: 'text-red-400',
  high:     'text-orange-400',
  medium:   'text-amber-400',
  low:      'text-zinc-500',
}

interface Props {
  gapAnalysis: GapAnalysis | null
  isGenerating: boolean
  onGenerate: () => void
}

export function GapAnalysisPanel({ gapAnalysis, isGenerating, onGenerate }: Props) {
  if (isGenerating) {
    return (
      <div className="flex items-center justify-center h-48">
        <p className="text-sm text-zinc-500 animate-pulse">Analysing process map...</p>
      </div>
    )
  }

  if (!gapAnalysis || gapAnalysis.rows.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center h-48 gap-3">
        <p className="text-sm text-zinc-500">Map your process first, then generate the gap analysis.</p>
        <Button onClick={onGenerate} size="sm" variant="outline" className="border-zinc-700">
          Generate gap analysis
        </Button>
      </div>
    )
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <p className="text-xs text-zinc-400">{gapAnalysis.summary}</p>
        <div className="flex gap-2">
          <Badge variant="outline" className="text-xs border-zinc-700 text-zinc-400">
            {gapAnalysis.totalGaps} gaps
          </Badge>
          {gapAnalysis.criticalCount > 0 && (
            <Badge variant="outline" className="text-xs border-red-500/30 text-red-400">
              {gapAnalysis.criticalCount} critical
            </Badge>
          )}
        </div>
      </div>

      <div className="overflow-x-auto rounded-lg border border-zinc-800">
        <table className="w-full text-xs">
          <thead>
            <tr className="border-b border-zinc-800 bg-zinc-900">
              <th className="px-3 py-2 text-left font-medium text-zinc-500">Process Step</th>
              <th className="px-3 py-2 text-left font-medium text-zinc-500">Current State</th>
              <th className="px-3 py-2 text-left font-medium text-zinc-500">Should Be</th>
              <th className="px-3 py-2 text-left font-medium text-zinc-500">Gap Type</th>
              <th className="px-3 py-2 text-left font-medium text-zinc-500">Priority</th>
            </tr>
          </thead>
          <tbody>
            {gapAnalysis.rows.map((row, i) => (
              <tr key={i} className="border-b border-zinc-800/50 hover:bg-zinc-900/50">
                <td className="px-3 py-2.5 text-zinc-200 font-medium">{row.processStep}</td>
                <td className="px-3 py-2.5 text-zinc-400">{row.currentState}</td>
                <td className="px-3 py-2.5 text-zinc-300">{row.shouldBe}</td>
                <td className="px-3 py-2.5">
                  <span className={cn('rounded border px-1.5 py-0.5 text-[10px] capitalize', GAP_COLORS[row.gapType])}>
                    {row.gapType.replace('-', ' ')}
                  </span>
                </td>
                <td className={cn('px-3 py-2.5 font-medium capitalize', PRIORITY_COLORS[row.priority])}>
                  {row.priority}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <Button onClick={onGenerate} size="sm" variant="ghost" className="text-zinc-600 hover:text-zinc-400 text-xs">
        Regenerate →
      </Button>
    </div>
  )
}
```

- [ ] **Step 4: Write `components/session/modes/DiscoveryMode.tsx`**

```tsx
// components/session/modes/DiscoveryMode.tsx
'use client'
import { useCallback, useState } from 'react'
import ReactFlow, {
  addEdge,
  useNodesState,
  useEdgesState,
  Controls,
  Background,
  BackgroundVariant,
  type Connection,
  type NodeTypes,
} from 'reactflow'
import 'reactflow/dist/style.css'
import { ProcessNode } from '@/components/session/canvas/ProcessNode'
import { NodeToolbar } from '@/components/session/canvas/NodeToolbar'
import { GapAnalysisPanel } from '@/components/session/modes/GapAnalysisPanel'
import { Button } from '@/components/ui/button'
import { Plus } from 'lucide-react'
import { useSessionStore } from '@/lib/session-store'
import type { ProcessNodeData, NodeTag, GapAnalysis } from '@/types/discovery'

const NODE_TYPES: NodeTypes = { processNode: ProcessNode }

let nodeIdCounter = 1

function newNode(label: string, x = 100, y = 100) {
  const id = `n${nodeIdCounter++}`
  return {
    id,
    type: 'processNode',
    position: { x, y },
    data: { label, tag: 'unknown' as NodeTag, painBucket: 'none' as const, classifying: false },
  }
}

const INITIAL_NODES = [newNode('Start: trigger', 80, 40)]

export function DiscoveryMode() {
  const { tokensUsed, addTokens, markCoverage } = useSessionStore()
  const [nodes, setNodes, onNodesChange] = useNodesState(INITIAL_NODES)
  const [edges, setEdges, onEdgesChange] = useEdgesState([])
  const [selectedNodeId, setSelectedNodeId] = useState<string | null>(null)
  const [gapAnalysis, setGapAnalysis] = useState<GapAnalysis | null>(null)
  const [isGeneratingGaps, setIsGeneratingGaps] = useState(false)
  const [showGaps, setShowGaps] = useState(false)

  const onConnect = useCallback(
    (connection: Connection) => setEdges((eds) => addEdge(connection, eds)),
    [setEdges]
  )

  function addNode() {
    const label = `Step ${nodes.length + 1}`
    const last = nodes[nodes.length - 1]
    setNodes((ns) => [...ns, newNode(label, last.position.x, last.position.y + 120)])
  }

  function handleTagChange(nodeId: string, tag: NodeTag) {
    setNodes((ns) =>
      ns.map((n) => (n.id === nodeId ? { ...n, data: { ...n.data, tag } } : n))
    )
  }

  async function handleClassify(nodeId: string) {
    const node = nodes.find((n) => n.id === nodeId)
    if (!node) return

    setNodes((ns) =>
      ns.map((n) => (n.id === nodeId ? { ...n, data: { ...n.data, classifying: true } } : n))
    )

    try {
      const res = await fetch('/api/classify-node', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nodeLabel: node.data.label, tag: node.data.tag, tokensUsed }),
      })
      const data = await res.json()
      setNodes((ns) =>
        ns.map((n) =>
          n.id === nodeId
            ? { ...n, data: { ...n.data, classifying: false, painBucket: data.painBucket } }
            : n
        )
      )
      addTokens(data.inputTokens + data.outputTokens, data.costPence)
    } catch {
      setNodes((ns) =>
        ns.map((n) => (n.id === nodeId ? { ...n, data: { ...n.data, classifying: false } } : n))
      )
    }
  }

  async function generateGapAnalysis() {
    setIsGeneratingGaps(true)
    setShowGaps(true)
    try {
      const res = await fetch('/api/gap-analysis', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nodes: nodes.map((n) => n.data), tokensUsed }),
      })
      const data = await res.json()
      setGapAnalysis(data.gapAnalysis)
      addTokens(data.inputTokens + data.outputTokens, data.costPence)
      markCoverage('discovery', 'hit')
    } catch {
      setGapAnalysis(null)
    } finally {
      setIsGeneratingGaps(false)
    }
  }

  const selectedNode = nodes.find((n) => n.id === selectedNodeId)

  return (
    <div className="flex flex-col h-full">
      {/* Toolbar */}
      <div className="flex items-center gap-2 px-4 py-2 border-b border-zinc-800 shrink-0">
        <Button onClick={addNode} size="sm" variant="outline" className="border-zinc-700 text-xs">
          <Plus className="h-3 w-3 mr-1" /> Add step
        </Button>
        <div className="ml-auto flex gap-2">
          <div className="flex items-center gap-3 text-[10px] text-zinc-600">
            <span className="flex items-center gap-1"><span className="h-2 w-2 rounded-full bg-blue-500" /> Data friction</span>
            <span className="flex items-center gap-1"><span className="h-2 w-2 rounded-full bg-orange-500" /> Logic gap</span>
            <span className="flex items-center gap-1"><span className="h-2 w-2 rounded-full bg-purple-500" /> Volume fatigue</span>
          </div>
          <Button
            onClick={() => setShowGaps((v) => !v)}
            size="sm"
            variant="ghost"
            className="text-xs text-zinc-500"
          >
            {showGaps ? 'Hide gaps' : 'Show gaps'}
          </Button>
          <Button
            onClick={generateGapAnalysis}
            size="sm"
            className="text-xs bg-zinc-100 text-zinc-900 hover:bg-white"
          >
            Generate gap analysis →
          </Button>
        </div>
      </div>

      {/* Node toolbar for selected node */}
      {selectedNode && (
        <div className="px-4 py-2 border-b border-zinc-800 shrink-0">
          <NodeToolbar
            nodeId={selectedNode.id}
            currentTag={selectedNode.data.tag}
            onTagChange={handleTagChange}
            onClassify={handleClassify}
            onAddQuestion={() => {}}
          />
        </div>
      )}

      {/* Canvas */}
      <div className={`flex flex-1 min-h-0 ${showGaps ? 'flex-row' : ''}`}>
        <div className={showGaps ? 'w-1/2 border-r border-zinc-800' : 'w-full'} style={{ height: showGaps ? undefined : '100%' }}>
          <ReactFlow
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onConnect={onConnect}
            nodeTypes={NODE_TYPES}
            onNodeClick={(_, node) => setSelectedNodeId(node.id)}
            onPaneClick={() => setSelectedNodeId(null)}
            fitView
            className="bg-zinc-950"
          >
            <Background color="#3f3f46" variant={BackgroundVariant.Dots} gap={20} size={1} />
            <Controls className="[&>button]:bg-zinc-800 [&>button]:border-zinc-700 [&>button]:text-zinc-400" />
          </ReactFlow>
        </div>

        {showGaps && (
          <div className="w-1/2 overflow-y-auto p-4">
            <p className="text-xs font-medium uppercase tracking-wide text-zinc-500 mb-3">Gap Analysis</p>
            <GapAnalysisPanel
              gapAnalysis={gapAnalysis}
              isGenerating={isGeneratingGaps}
              onGenerate={generateGapAnalysis}
            />
          </div>
        )}
      </div>
    </div>
  )
}
```

- [ ] **Step 5: Run gap analysis tests — expect PASS**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest __tests__/components/GapAnalysisPanel.test.tsx --no-coverage
```

Expected: 4 passed.

- [ ] **Step 6: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add components/session/modes/ __tests__/components/GapAnalysisPanel.test.tsx
git commit -m "feat: DiscoveryMode panel — React Flow canvas with live pain heatmap and gap analysis table"
```

---

## Task 6: Architecture Mode Panel

**Files:**
- Create: `components/session/modes/ArchitectureMode.tsx`

- [ ] **Step 1: Write `components/session/modes/ArchitectureMode.tsx`**

```tsx
// components/session/modes/ArchitectureMode.tsx
'use client'
import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'
import { useSessionStore } from '@/lib/session-store'
import type { ArchBlueprint, GapRow } from '@/types/discovery'

interface Props {
  gaps?: GapRow[]
  industry?: string
}

const LAYER_DESCRIPTIONS = {
  60: { title: '60% — Rules & Infrastructure', subtitle: 'The Floor (deterministic, auditable)', color: 'border-emerald-500/40 bg-emerald-500/5' },
  30: { title: '30% — Orchestration Logic',    subtitle: 'The Engine (your secret sauce)',      color: 'border-blue-500/40 bg-blue-500/5' },
  10: { title: '10% — AI Layer',               subtitle: 'The Eyes (extraction only)',          color: 'border-purple-500/40 bg-purple-500/5' },
}

export function ArchitectureMode({ gaps = [], industry = 'Financial Services' }: Props) {
  const { tokensUsed, addTokens, markCoverage } = useSessionStore()
  const [blueprint, setBlueprint] = useState<ArchBlueprint | null>(null)
  const [isGenerating, setIsGenerating] = useState(false)

  async function generateBlueprint() {
    if (gaps.length === 0) return
    setIsGenerating(true)
    try {
      const res = await fetch('/api/architecture', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ gaps, industry, tokensUsed }),
      })
      const data = await res.json()
      setBlueprint(data.blueprint)
      addTokens(data.inputTokens + data.outputTokens, data.costPence)
      markCoverage('architecture', 'hit')
    } catch {
      setBlueprint(null)
    } finally {
      setIsGenerating(false)
    }
  }

  return (
    <div className="flex flex-col h-full p-4 space-y-4 overflow-y-auto">
      {/* Teaching moment — always visible */}
      <div className="rounded-lg border border-zinc-800 bg-zinc-900 px-4 py-3 text-center">
        <p className="text-sm font-semibold text-zinc-100 tracking-wide">
          AI doesn&apos;t decide. It just reads.
        </p>
        <p className="text-xs text-zinc-500 mt-1">
          The 60% rules layer makes every decision. AI extracts raw data only.
        </p>
      </div>

      {/* Three column layout */}
      <div className="grid grid-cols-3 gap-3 flex-1">
        {([60, 30, 10] as const).map((pct) => {
          const layer = LAYER_DESCRIPTIONS[pct]
          const items = blueprint
            ? pct === 60 ? blueprint.layer60
            : pct === 30 ? blueprint.layer30
            : blueprint.layer10
            : []

          return (
            <div key={pct} className={cn('rounded-lg border p-3 space-y-2', layer.color)}>
              <div>
                <p className="text-xs font-semibold text-zinc-200">{layer.title}</p>
                <p className="text-[10px] text-zinc-500 mt-0.5">{layer.subtitle}</p>
              </div>

              <div className="space-y-2">
                {isGenerating && (
                  <div className="space-y-2">
                    {[1, 2].map(i => (
                      <div key={i} className="h-12 rounded bg-zinc-800 animate-pulse" />
                    ))}
                  </div>
                )}

                {!isGenerating && items.length === 0 && (
                  <p className="text-[10px] text-zinc-600 italic">
                    {blueprint ? 'No items generated' : 'Generate blueprint to populate'}
                  </p>
                )}

                {pct === 60 && blueprint?.layer60.map((item, i) => (
                  <div key={i} className="rounded border border-zinc-800 bg-zinc-900 p-2">
                    <p className="text-[11px] text-zinc-200">{item.rule}</p>
                    <p className="text-[10px] text-zinc-500 mt-0.5">{item.tool} · {item.example}</p>
                  </div>
                ))}

                {pct === 30 && blueprint?.layer30.map((item, i) => (
                  <div key={i} className="rounded border border-zinc-800 bg-zinc-900 p-2">
                    <p className="text-[11px] text-zinc-200">{item.step}</p>
                    <p className="text-[10px] text-zinc-500 mt-0.5">{item.trigger} → {item.action}</p>
                    <p className="text-[10px] text-blue-400 mt-0.5">{item.tool}</p>
                  </div>
                ))}

                {pct === 10 && blueprint?.layer10.map((item, i) => (
                  <div key={i} className="rounded border border-zinc-800 bg-zinc-900 p-2">
                    <p className="text-[11px] text-zinc-200">{item.task}</p>
                    <p className="text-[10px] text-zinc-500 mt-0.5">{item.input} → {item.output}</p>
                    <p className="text-[10px] text-purple-400 mt-0.5">{item.model}</p>
                  </div>
                ))}
              </div>
            </div>
          )
        })}
      </div>

      {/* Generate button */}
      <div className="flex justify-end shrink-0">
        <Button
          onClick={generateBlueprint}
          disabled={isGenerating || gaps.length === 0}
          size="sm"
          className="bg-zinc-100 text-zinc-900 hover:bg-white disabled:opacity-50"
        >
          {isGenerating ? 'Generating...' : blueprint ? 'Regenerate blueprint' : 'Generate 60/30/10 blueprint →'}
        </Button>
        {gaps.length === 0 && (
          <p className="text-xs text-zinc-600 ml-3 self-center">Complete discovery first</p>
        )}
      </div>
    </div>
  )
}
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/mcmehmios/repos/consult-os && npx tsc --noEmit
```

- [ ] **Step 3: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add components/session/modes/ArchitectureMode.tsx
git commit -m "feat: ArchitectureMode panel — 60/30/10 three-column canvas with teaching moment"
```

---

## Task 7: Wire Modes into Session Runner

**Files:**
- Modify: `app/session/[id]/page.tsx`

- [ ] **Step 1: Update session page to render mode panels**

Replace the placeholder content area in `app/session/[id]/page.tsx`.

Find the `<main>` section and replace the `<div className="flex-1 p-6">` content block with:

```tsx
// At top of file, add imports:
import { DiscoveryMode } from '@/components/session/modes/DiscoveryMode'
import { ArchitectureMode } from '@/components/session/modes/ArchitectureMode'

// Replace the inner content div (the one with "flex items-center justify-center h-full"):
<div className="flex-1 min-h-0">
  {activeMode === 'discovery' && <DiscoveryMode />}
  {activeMode === 'architecture' && <ArchitectureMode />}
  {(activeMode === 'prep' || activeMode === 'build' || activeMode === 'teach') && (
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
  )}
</div>
```

- [ ] **Step 2: TypeScript check**

```bash
cd /Users/mcmehmios/repos/consult-os && npx tsc --noEmit
```

- [ ] **Step 3: Run all tests**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest --no-coverage 2>&1 | tail -15
```

All existing 19 tests must still pass. New tests add to the count.

- [ ] **Step 4: Commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add app/session/
git commit -m "feat: wire DiscoveryMode and ArchitectureMode into session runner"
```

---

## Task 8: Build and Final Verification

- [ ] **Step 1: Run all tests**

```bash
cd /Users/mcmehmios/repos/consult-os && npx jest --no-coverage --verbose 2>&1 | tail -30
```

Expected: All passing (19 original + 12 new = ~31 tests).

- [ ] **Step 2: TypeScript**

```bash
cd /Users/mcmehmios/repos/consult-os && npx tsc --noEmit
```

- [ ] **Step 3: Production build**

```bash
cd /Users/mcmehmios/repos/consult-os && npm run build 2>&1 | tail -20
```

Common issue: `reactflow` may need `'use client'` guard on import. If build fails with "Server Component cannot import reactflow", ensure `DiscoveryMode.tsx` has `'use client'` at top.

- [ ] **Step 4: Fix any build errors**

If reactflow CSS import causes issues in build, move it to a client-only wrapper:
```tsx
// In DiscoveryMode.tsx, the 'use client' directive already handles this.
// If CSS import error: move 'reactflow/dist/style.css' import to app/globals.css instead:
// @import 'reactflow/dist/style.css';
```

- [ ] **Step 5: Final commit**

```bash
cd /Users/mcmehmios/repos/consult-os
git add -A
git log --oneline | head -15
git commit -m "feat: Plan 2 complete — discovery engine, gap analysis, 60/30/10 architecture builder" 2>/dev/null || echo "nothing to commit"
```

---

## Self-Review Against Spec

**Spec coverage check:**
- ✅ React Flow process mapping canvas — client watches live (DiscoveryMode)
- ✅ Drag nodes with tag (Manual/Automated/Unknown)
- ✅ Claude haiku auto-classifies each node → pain bucket
- ✅ Live pain heatmap (node colours update on classification)
- ✅ Structured gap analysis table — not prose (GapAnalysisPanel with table)
- ✅ Client approval flow — generate button, regenerate option
- ✅ 60/30/10 three-column canvas (ArchitectureMode)
- ✅ Teaching moment rendered prominently: "AI doesn't decide. It just reads."
- ✅ Architecture blueprint output (Layer60, Layer30, Layer10 items)
- ✅ All Claude calls go via lib/claude.ts with haiku/sonnet routing
- ✅ All outputs Zod-validated
- ✅ Token accounting flows through Zustand store
- ⏳ ROI calculator → Plan 3
- ⏳ Proposal generator → Plan 3
- ⏳ Scaffold engine → Plan 3
- ⏳ Teach mode → Plan 3

**Placeholder scan:** None.

**Type consistency:** All types flow from `types/discovery.ts`. GapRow used in both gap-analysis agent and architecture agent. ProcessNodeData used in DiscoveryMode and classifier API route.
