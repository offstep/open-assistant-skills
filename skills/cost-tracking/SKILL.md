---

name: cost-tracking
version: 1.0.0
description: Track and report Claude Code token usage, spending, and budgets from the local ECC cost-tracker metrics log. Use when the user asks about costs, spending, usage, tokens, budgets, or cost breakdowns by model, session, or date.
metadata:
  origin: community
---

# Cost Tracking

Use this skill to analyze Claude Code cost and usage history from the metrics log
that ECC's `stop:cost-tracker` hook writes.

## Where the data lives

The tracker appends one JSON object per session-stop to
`~/.claude/metrics/costs.jsonl`. Each row is a **cumulative snapshot for that
session**, so to total spend you take the **latest row per `session_id`** and
sum across sessions — summing every row multiply-counts.

ECC also maintains internal per-session files under
`~/.claude/metrics/cost-snapshots/` so runtime hooks can read the current
session total without rescanning all history. Treat those files as a
rebuildable cache; each snapshot stores a byte cursor so only newly appended
rows are scanned. Stable reads are O(1), while updates are O(new bytes). Stale
entries are pruned after 30 days or when the directory exceeds 512 sessions.
Cold catch-up work is limited to 16 MiB per hook invocation, and malformed
unterminated rows larger than 1 MiB are discarded with a resumable cursor.
Reports and exports should continue to use `costs.jsonl`.

Row schema:

| Field | Meaning |
| --- | --- |
| `timestamp` | ISO timestamp of the snapshot |
| `session_id` | Claude Code session identifier |
| `transcript_path` | Path to the session transcript |
| `model` | Model used |
| `input_tokens` / `output_tokens` | Token counts |
| `cache_write_tokens` / `cache_read_tokens` | Prompt-cache token counts |
| `estimated_cost_usd` | Precomputed cumulative cost in USD for the session |

Prefer `estimated_cost_usd` over hand-calculating pricing — model and cache
prices change, and the tracker is the source of truth.

## When to Use

- The user asks "how much have I spent?", "what did this session cost?", or
  "what is my token usage?"
- The user mentions budgets, spending limits, overruns, or cost controls.
- The user wants a cost breakdown by model, session, or date, or a CSV export.

## How It Works

First verify the log exists (use `node`, not `sqlite3` — the tracker writes
JSONL, and `node` is cross-platform):

```bash
node -e 'const fs=require("fs"),os=require("os"),p=require("path");const f=p.join(os.homedir(),".claude","metrics","costs.jsonl");console.log(fs.existsSync(f)?"cost log found":"cost log not found: "+f)'
```

If the log is missing, do not fabricate usage data. Tell the user that cost
tracking populates after the first session ends with the `stop:cost-tracker`
hook enabled.

## Example — summary, by model, last 7 days

Stream the JSONL file rather than loading every row into memory. Keep only the latest valid snapshot for each real `session_id`; never use `transcript_path` or `timestamp` as a fallback session key, because that can double-count. The example uses the machine's local timezone for "today" and "yesterday" and does not print transcript paths or session IDs.

```bash
node <<'NODE'
const fs=require("node:fs"),os=require("node:os"),path=require("node:path");
const readline=require("node:readline");
(async()=>{
 const file=path.join(os.homedir(),".claude","metrics","costs.jsonl");
 try {
  const st=fs.lstatSync(file);
  if(st.isSymbolicLink()||!st.isFile()){console.log("cost log is not a regular file");return;}
 } catch {console.log("cost log not found");return;}
 const latest=new Map();let malformed=0,missingSession=0;
 const input=readline.createInterface({input:fs.createReadStream(file,{encoding:"utf8"}),crlfDelay:Infinity});
 for await (const line of input) {
  if(!line.trim()) continue;
  if(line.length>1024*1024){malformed++;continue;}
  let row;try{row=JSON.parse(line)}catch{malformed++;continue;}
  if(!row||typeof row!=="object"||typeof row.session_id!=="string"||!row.session_id){missingSession++;continue;}
  const ts=Date.parse(row.timestamp||"");
  if(!Number.isFinite(ts)){malformed++;continue;}
  const previous=latest.get(row.session_id);
  if(!previous||ts>previous.ts) latest.set(row.session_id,{row,ts});
 }
 const rows=[...latest.values()].map(x=>x.row);
 const cost=r=>{const n=Number(r.estimated_cost_usd);return Number.isFinite(n)&&n>=0?n:0};
 const day=d=>[d.getFullYear(),String(d.getMonth()+1).padStart(2,"0"),String(d.getDate()).padStart(2,"0")].join("-");
 const localDay=r=>{const d=new Date(r.timestamp);return Number.isNaN(d.getTime())?"unknown":day(d)};
 const today=day(new Date()),yesterday=day(new Date(Date.now()-86400000));
 const sum=a=>a.reduce((n,r)=>n+cost(r),0),fmt=n=>"$"+n.toFixed(4);
 console.log("today: "+fmt(sum(rows.filter(r=>localDay(r)===today)))+" | yesterday: "+fmt(sum(rows.filter(r=>localDay(r)===yesterday)))+" | total: "+fmt(sum(rows))+" ("+rows.length+" sessions)");
 const models=new Map();for(const r of rows){const m=String(r.model||"(unknown)");models.set(m,(models.get(m)||0)+cost(r));}
 console.log("by model:");[...models.entries()].sort((a,b)=>b[1]-a[1]).forEach(([m,v])=>console.log("  "+fmt(v)+"  "+m));
 console.log("excluded malformed/oversized rows: "+malformed+" | missing session IDs: "+missingSession);
})().catch(e=>{console.error("Unable to read cost log safely");process.exitCode=1;});
NODE
```

The log is local usage telemetry, not necessarily the provider's final invoice. Treat `estimated_cost_usd` as the tracker's estimate and reconcile it against the provider billing/usage export for financial reporting.
## Reporting Guidance

When presenting cost data, include today's spend vs yesterday in the machine's local timezone, total across sessions with valid session IDs, a by-model breakdown, malformed/missing-ID counts, and the fact that the tracker amount is estimated. Format sub-dollar amounts
with four decimals, larger amounts with two.

## Anti-Patterns

- Do not sum every row — they are cumulative per session; reduce to the latest valid row per `session_id` first.
- Do not estimate costs from raw token counts when `estimated_cost_usd` is present.
- Do not assume the log exists without checking.
- Do not hard-code current model pricing in user-facing answers.
- Do not recommend installing unreviewed hooks or plugins that execute arbitrary code.

## Related

- `/cost-report` - Command-form report over the same metrics log.
- `cost-aware-llm-pipeline` - Model-routing and budget-design patterns.
- `token-budget-advisor` - Context and token-budget planning.
- `strategic-compact` - Context compaction to reduce repeated token spend.

## Privacy and billing boundaries

- Treat `transcript_path`, `session_id`, project names, and local metrics as potentially sensitive. Do not print or export them unless explicitly requested and necessary.
- Check that the metrics file is a regular non-symlink file and use streaming parsing with bounded line sizes. Malformed records and rows without stable session IDs must be counted as excluded, not silently assigned a new key.
- The tracker's `estimated_cost_usd` is a local estimate. Provider invoices/usage exports are authoritative for billing and may differ because of price changes, cache usage, retries, provider credits, or model-specific billing rules.
- Never install a cost-tracking hook without explicit user approval; inspect the hook's code and permissions first.

## References consulted for this review

- Node.js, Readline API: https://nodejs.org/api/readline.html
- Node.js, File system streams: https://nodejs.org/api/fs.html
