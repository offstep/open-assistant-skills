"""Fast structural checks for the skill registry (stdlib only)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry.json"


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))
        cls.skills = cls.data["skills"]

    def test_unique_ids_and_paths(self):
        ids = [item["id"] for item in self.skills]
        paths = [item["path"] for item in self.skills]
        self.assertEqual(len(ids), len(set(ids)), "duplicate skill IDs")
        self.assertEqual(len(paths), len(set(paths)), "duplicate skill paths")

    def test_every_registry_entry_has_skill_file_and_valid_frontmatter(self):
        for item in self.skills:
            with self.subTest(skill=item["id"]):
                path = ROOT / item["path"]
                self.assertTrue(path.is_file(), f"missing {item['path']}")
                content = path.read_text(encoding="utf-8")
                match = re.match(r"^---\n(.*?)\n---\n", content, re.S)
                self.assertIsNotNone(match, "missing YAML frontmatter")
                frontmatter = match.group(1)
                self.assertRegex(frontmatter, r"(?m)^name:\s*\S")
                self.assertRegex(frontmatter, r"(?m)^description:\s*\S")
                name = re.search(r"(?m)^name:\s*(.+)$", frontmatter).group(1).strip().strip("\"'")
                self.assertEqual(name, item["id"])
                self.assertRegex(frontmatter, r"(?m)^version:\s*\d+\.\d+\.\d+")
                self.assertTrue(content.strip())

    def test_upstream_skills_have_provenance_and_license(self):
        for item in self.skills:
            if item.get("origin") != "adapted-upstream":
                continue
            with self.subTest(skill=item["id"]):
                folder = ROOT / "skills" / item["id"]
                self.assertTrue((folder / "LICENSE").is_file())
                self.assertTrue((folder / "UPSTREAM.md").is_file())
                self.assertTrue(item.get("upstream"))
                self.assertTrue(item.get("license"))

    def test_all_skill_files_are_registered(self):
        registered = {item["path"] for item in self.skills}
        actual = {str(path.relative_to(ROOT)) for path in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(actual, registered, f"unregistered={actual-registered}, missing={registered-actual}")

    def test_registered_behavioral_cases_match_skill_ids(self):
        cases_path = ROOT / "tests" / "behavioral" / "cases.json"
        cases_data = json.loads(cases_path.read_text(encoding="utf-8"))
        cases = cases_data["cases"]
        case_ids = [case["id"] for case in cases]
        self.assertEqual(len(case_ids), len(set(case_ids)), "duplicate behavioral case IDs")
        registered = {item["id"]: item for item in self.skills}
        cases_by_skill = {}
        for case in cases:
            self.assertIn(case["skill"], registered, f"unknown skill in case {case['id']}")
            cases_by_skill.setdefault(case["skill"], set()).add(case["id"])
            self.assertTrue(case.get("must_contain"), f"missing positive assertions in {case['id']}")
            self.assertTrue(case.get("must_not_contain"), f"missing negative assertions in {case['id']}")
        for skill in self.skills:
            for case_id in skill.get("tests", []):
                self.assertIn(case_id, case_ids, f"missing behavioral case {case_id}")
                self.assertIn(case_id, cases_by_skill.get(skill["id"], set()))

    def test_scenario_plans_exist(self):
        scenarios = list((ROOT / "tests" / "scenarios").glob("*.md"))
        self.assertGreaterEqual(len(scenarios), 2)
        for path in scenarios:
            self.assertTrue(path.read_text(encoding="utf-8").strip())


    def test_batch_01_security_and_quality_regressions(self):
        """Guard against known defects found in the first ten-skill review."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        ecommerce_ab = read("ab-testing-ecommerce")
        self.assertIn("45,000 visitors per variant", ecommerce_ab)
        self.assertIn("Google Optimize was discontinued", ecommerce_ab)
        self.assertNotIn("8,600 sessions per variant", ecommerce_ab)
        self.assertNotIn("Create a Google Optimize account", ecommerce_ab)

        pricing_ab = read("ab-testing-pricing")
        self.assertIn("function normalCDF", pricing_ab)
        self.assertIn("Invalid experiment counts", pricing_ab)
        self.assertIn("Variant weights must be positive and sum to 100", pricing_ab)
        self.assertNotIn("100 conversions per variant", pricing_ab)

        commerce_a11y = read("accessibility-commerce")
        self.assertIn("are not substitutes", commerce_a11y)
        self.assertNotIn("AccessiBe", commerce_a11y)
        self.assertNotIn("EqualWeb", commerce_a11y)

        account_security = read("account-security")
        self.assertIn("do not strip plus-addressing", account_security)
        self.assertNotIn("strip `+` aliases", account_security)
        self.assertIn("maxAge: 30 * 60", account_security)

        ap = read("accounts-payable-management")
        self.assertIn("Do not configure an AI agent to auto-approve", ap)
        self.assertIn("maker-checker", ap)

        ar = read("accounts-receivable-automation")
        self.assertIn("payment state, disputes", ar)
        self.assertIn("request approval", ar)

        affiliate = read("affiliate-program")
        self.assertIn("const safePath", affiliate)
        self.assertIn("commissionAmountCents: commissionCents", affiliate)
        self.assertNotIn("res.redirect(req.query.redirect", affiliate)

        audit = read("agent-architecture-audit")
        self.assertIn("Default to a read-only audit", audit)
        self.assertIn("untrusted data", audit)
        self.assertIn("Do not print secret values", audit)

        evaluation = read("agent-eval")
        self.assertIn("A worktree is not a security boundary", evaluation)
        self.assertIn("network disabled by default", evaluation)


    def test_batch_02_security_and_authorization_regressions(self):
        """Guard against unsafe authority, payment, and automation guidance."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        harness = read("agent-harness-construction")
        self.assertIn("actual tool handler", harness)
        self.assertIn("Never let an agent call a policy-management tool", harness)

        introspection = read("agent-introspection-debugging")
        self.assertIn("Redact tokens", introspection)
        self.assertIn("Stop repeated attempts", introspection)

        payment = read("agent-payment-x402")
        self.assertIn("agentwallet-sdk@8.0.0", payment)
        self.assertNotIn("agentwallet-sdk@6.0.0", payment)
        self.assertIn("`exact` scheme", payment)
        self.assertIn("generally irreversible", payment)
        self.assertIn("explicit user confirmation", payment)
        self.assertNotIn("no custodial risk", payment.lower())

        gateway = read("agent-runtime-gateway-smoke-test")
        self.assertIn("public network exposure", gateway)
        self.assertIn("do not switch a shared production app", gateway)

        hardening = read("agent-security-hardening")
        self.assertIn("illustrative application policy", hardening)
        self.assertNotIn("issue-defined hard maximum", hardening)

        self_eval = read("agent-self-evaluation")
        self.assertIn("not an independent assessment", self_eval)
        self.assertIn("self-assessed", self_eval)

        sorter = read("agent-sort")
        self.assertIn("read-only inventory", sorter)
        self.assertIn("explicit user approval", sorter)

        engineering = read("agentic-engineering")
        self.assertIn("explicit user approval", engineering)
        self.assertIn("spend ceiling", engineering)

        os_skill = read("agentic-os")
        self.assertIn("Scheduled tasks must have an explicit owner", os_skill)
        self.assertIn("outreach", os_skill)

        ai_first = read("ai-first-engineering")
        self.assertIn("accountable human ownership", ai_first)
        self.assertIn("explicit approval", ai_first)


    def test_batch_03_privacy_api_and_attribution_regressions(self):
        """Guard current platform guidance and core security boundaries."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        regression = read("ai-regression-testing")
        self.assertIn("if (body !== undefined)", regression)
        self.assertIn("Test requests must stay on localhost", regression)
        self.assertIn("does not prove", regression)
        self.assertNotIn("cannot happen again", regression)

        analytics = read("analytics-integration")
        self.assertIn("while respecting browser privacy controls and user consent", analytics)
        self.assertIn("ad_user_data", analytics)
        self.assertIn("ad_personalization", analytics)
        self.assertIn("Google & YouTube", analytics)

        android = read("android-clean-architecture")
        self.assertIn("sanitizeHeader", android)
        self.assertIn("HttpHeaders.Authorization", android)
        self.assertIn("unknown values", android)

        angular = read("angular-developer")
        self.assertIn("Route guards improve navigation UX but are not authorization", angular)
        self.assertIn("server", angular.lower())

        connector = read("api-connector-builder")
        self.assertIn("SSRF", connector)
        self.assertIn("explicit user authorization", connector)

        api = read("api-design")
        self.assertIn("idempotency keys", api)
        self.assertIn("integrity-protected cursor", api)

        applovin = read("applovin-ads-integration")
        self.assertIn("applovin-sdk:13.7.1", applovin)
        self.assertIn("Pass only when necessary", applovin)
        self.assertNotIn("minimum $200/day", applovin)
        self.assertNotIn("start at 200%", applovin)

        adr = read("architecture-decision-records")
        self.assertIn("Never include API keys", adr)
        self.assertIn("not authorization to implement", adr)

        article = read("article-writing")
        self.assertIn("Never fabricate quotes", article)
        self.assertIn("verify claims against current primary sources", article)

        attribution = read("attribution-modeling")
        self.assertIn("deprecated in November 2023", attribution)
        self.assertIn("Google Ads has separate data-volume recommendations", attribution)
        self.assertNotIn("400+ conversions per month to activate", attribution)
        self.assertIn("incrementality", attribution)


    def test_batch_04_credit_benchmark_and_asset_safety_regressions(self):
        """Guard financial, automation, benchmark, and asset-inspection boundaries."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        audit = read("automation-audit-ops")
        self.assertIn("start read-only", audit)
        self.assertIn("explicit approval", audit)

        harness = read("autonomous-agent-harness")
        self.assertIn("Never auto-approve", harness)
        self.assertIn("Persistent memory", harness)

        loops = read("autonomous-loops")
        self.assertIn("DEPRECATED", loops)
        self.assertIn("continuous-agent-loop", loops)

        b2b = read("b2b-commerce")
        self.assertIn("Number.isSafeInteger", b2b)
        self.assertIn("result.rowCount !== 1", b2b)
        self.assertIn("DbTransaction", b2b)
        self.assertNotIn("2147483647", b2b)

        backend = read("backend-patterns")
        self.assertIn("scoreB - scoreA", backend)
        self.assertIn("RAISE;", backend)
        self.assertIn("isRetryableReadError", backend)
        self.assertIn("JWTPayloadSchema", backend)
        self.assertIn("teaching example only", backend)

        benchmark = read("benchmark")
        self.assertIn("Do not run load tests against production", benchmark)
        self.assertIn("project-specific", benchmark)

        methodology = read("benchmark-methodology")
        self.assertIn("missing evidence as unknown", methodology)
        self.assertIn("public, lawfully accessible sources", methodology)

        optimization = read("benchmark-optimization-loop")
        self.assertIn("max spend", optimization)
        self.assertIn("explicit approvals", optimization)

        bengali = read("bengali-nlp")
        self.assertIn("cannot reliably distinguish Bengali language from Assamese", bengali)

        blender = read("blender-motion-state-inspection")
        self.assertIn("do not enable auto-execution", blender)
        self.assertIn("degrees/second", blender)


    def test_batch_05_consent_finance_and_monitoring_regressions(self):
        """Guard privacy, financial disclosures, current integrations, and monitoring scope."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        blueprint = read("blueprint")
        self.assertIn("wait for explicit approval", blueprint)
        self.assertIn("symlink escapes", blueprint)

        bot = read("bot-protection")
        self.assertIn("http.user_agent eq", bot)
        self.assertIn("proxied through Cloudflare", bot)
        self.assertIn("transactional reservation ledger", bot)
        self.assertIn("hosted checkout", bot)

        discovery = read("brand-discovery")
        self.assertIn("obtain consent", discovery)
        self.assertIn("explicit approval of the output location", discovery)

        voice = read("brand-voice")
        self.assertIn("Do not imitate a living person's distinctive voice", voice)

        brownfield = read("brownfield-retrospective")
        self.assertIn("Phases 0–3 are read-only", brownfield)
        self.assertIn("separate authorization", brownfield)

        bun = read("bun-runtime")
        self.assertIn("currently Beta", bun)
        self.assertIn("1.4.x", bun)
        self.assertIn("engines.node", bun)

        bnpl = read("buy-now-pay-later")
        self.assertIn("Merchant processing fees and consumer APR are different things", bnpl)
        self.assertIn("Shop Pay Installments", bnpl)
        self.assertIn("Never describe every BNPL plan as interest-free", bnpl)

        canary = read("canary-watch")
        self.assertIn("SSRF", canary)
        self.assertIn("successful deployment event", canary)
        self.assertIn("fixed interval, duration, request budget", canary)

        carrier = read("carrier-relationship-management")
        self.assertIn("FMCSA Motus Public Company Search", carrier)
        self.assertIn("L&I is historical-only", carrier)
        self.assertIn("Never automatically suspend a carrier", carrier)

        cart = read("cart-abandonment-recovery")
        self.assertIn("https://a.klaviyo.com/api/events", cart)
        self.assertIn("2026-10-15", cart)
        self.assertIn("unique_id", cart)
        self.assertIn("channel-specific consent", cart)
        self.assertIn("const res = await fetch", cart)


    def test_batch_06_financial_messaging_and_operational_regressions(self):
        """Guard checkout/cart, SMS, finance, imports, and infrastructure safety."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        cart = read("cart-logic")
        self.assertIn("2026-10", cart)
        self.assertNotIn("2024-01", cart)
        self.assertIn("explicit merge rules", cart)
        self.assertIn("Discount Functions", cart)
        self.assertIn("userErrors", cart)

        sms = read("cart-recovery-sms")
        self.assertIn("channel-specific", sms)
        self.assertIn("A2P 10DLC", sms)
        self.assertIn("STOP", sms)
        self.assertNotIn("20–35% recovery rates", sms)

        cash = read("cash-flow-forecasting")
        self.assertIn("account-specific payout", cash)
        self.assertIn("jurisdiction-specific", cash)
        self.assertIn("Undrawn credit facilities are not cash", cash)
        self.assertNotIn("BNPL providers pay merchant immediately", cash)

        catalog = read("catalog-import-export")
        self.assertIn("resolveApprovedImportPath", catalog)
        self.assertIn("createReadStream(safePath)", catalog)
        self.assertIn("max_record_size", catalog)
        self.assertIn("formula injection", catalog)
        self.assertIn("inventory_quantity: z.coerce.number().int().min(0).optional()", catalog)

        impact = read("change-impact")
        self.assertIn("read-only by default", impact)
        self.assertIn("separately authorizes", impact)

        chargeback = read("chargeback-management-prevention")
        self.assertIn("Visa's VAMP", chargeback)
        self.assertIn("CE 3.0", chargeback)
        self.assertIn("only eligible Shop Pay orders", chargeback)
        self.assertNotIn("above 1% (Visa)", chargeback)

        checkout = read("checkout-flow-optimization")
        self.assertIn("ExpressCheckoutElement", checkout)
        self.assertIn("checkout.liquid", checkout)
        self.assertIn("Google Optimize was sunset in 2023", checkout)
        self.assertNotIn("PaymentRequestButtonElement, useStripe", checkout)

        cisco = read("cisco-ios-patterns")
        self.assertIn("explicit change authorization", cisco)
        self.assertIn("configuration backup", cisco)
        self.assertIn("write erase", cisco)

        ck = read("ck")
        self.assertIn("argv array", ck)
        self.assertIn("obtain confirmation before deletion", ck)
        self.assertIn("reject path traversal", ck.lower())

        click = read("click-path-audit")
        self.assertIn("synthetic accounts", click)
        self.assertIn("Do not submit real payments", click)
        self.assertIn("Do not click delete", click)


    def test_batch_07_data_integrity_and_competitive_evidence_regressions(self):
        """Guard database semantics, accounting, gateways, and research integrity."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        clickhouse = read("clickhouse-io")
        self.assertIn("ReplacingMergeTree", clickhouse)
        self.assertIn("asynchronous background merges", clickhouse)
        self.assertIn("AggregateFunction(count)", clickhouse)
        self.assertIn("Bind query values as parameters", clickhouse)

        tour = read("code-tour")
        self.assertIn("only create", tour.lower())
        self.assertIn("approval before saving", tour)
        self.assertIn("ref", tour)

        onboarding = read("codebase-onboarding")
        self.assertIn("read-only", onboarding)
        self.assertIn("Do not execute package scripts", onboarding)
        self.assertIn("do not read `.env`", onboarding)

        health = read("codehealth-mcp")
        self.assertIn("secret manager", health)
        self.assertIn("pin", health.lower())
        self.assertIn("A score regression triggers investigation", health)

        standards = read("coding-standards")
        self.assertIn("Local mutation is valid", standards)
        self.assertIn("concurrency limits", standards)

        cogs = read("cogs-tracking-allocation")
        self.assertIn("FOR UPDATE", cogs)
        self.assertIn("idempotencyKey", cogs)
        self.assertIn("BigInt", cogs)
        self.assertIn("recoverable vat", cogs.lower())

        gateway = read("commerce-api-gateway")
        self.assertIn("available: false, status: 'unknown'", gateway)
        self.assertIn("getCartForCustomer", gateway)
        self.assertIn("require_authentication: true", gateway)
        self.assertIn("never apply a global", gateway.lower())

        commercejs = read("commerce-js-integration")
        self.assertIn("archived in October 2024", commercejs)
        self.assertIn("do not use it for a new production store", commercejs)

        platform = read("competitive-platform-analysis")
        self.assertIn("do not invent one", platform)
        self.assertIn("Mark missing pricing/metrics as unknown", platform)
        self.assertIn("lawfully accessible", platform)

        report = read("competitive-report-structure")
        self.assertIn("white-space claim is a hypothesis", report)
        self.assertIn("Do not turn 1–5 ordinal scores into false precision", report)


if __name__ == "__main__":
    unittest.main(verbosity=2)


    def test_batch_08_composable_kmp_config_and_content_regressions(self):
        """Guard the batch 08 fixes for distributed systems, KMP, config and editorial safety."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        composable = read("composable-commerce")
        self.assertIn("available: false", composable)
        self.assertIn("transactional outbox", composable)
        self.assertIn("idempotent", composable)
        self.assertIn("FailedEntryCount", composable)
        self.assertNotIn("available: true", composable)

        compose = read("compose-multiplatform-patterns")
        self.assertIn("searchJob?.cancel()", compose)
        self.assertIn("CancellationException", compose)
        self.assertIn("commonMain", compose)
        self.assertIn("WindowInsets", compose)

        gc = read("config-gc")
        self.assertIn("read-only inventory", gc)
        self.assertIn("symlinks", gc)
        self.assertIn("one item at a time", gc)
        self.assertIn("atomically replace", gc)

        health = read("config-health")
        self.assertIn("full permissions", health)
        self.assertIn("explicit consent", health)
        self.assertIn("unparsed", health)
        self.assertIn("bounded timeout", health)

        configure = read("configure-ecc")
        self.assertIn("exact version", configure)
        self.assertIn("separate proposed mutation", configure)
        self.assertIn("explicit confirmation", configure)

        connections = read("connections-optimizer")
        self.assertIn("approved developers", connections)
        self.assertIn("first-degree connections", connections)
        self.assertIn("Never auto-follow", connections)
        self.assertIn("Do not scrape", connections)

        commerce = read("content-commerce")
        self.assertIn("November 2023", commerce)
        self.assertIn("Rich Results Test", commerce)
        self.assertIn("incremental revenue", commerce)
        self.assertNotIn("first product recommendation within the first 400 words", commerce)

        engine = read("content-engine")
        self.assertIn("rights and permission", engine)
        self.assertIn("explicit approval", engine)
        self.assertIn("destination/account", engine)

        cache = read("content-hash-cache-pattern")
        self.assertIn("64 lowercase hexadecimal", cache)
        self.assertIn("atomic", cache)
        self.assertIn("processor/schema version", cache)
        self.assertIn("untrusted input", cache)

        context = read("context-and-decisions")
        self.assertIn("Do not store credentials", context)
        self.assertIn("needs confirmation", context)
        self.assertIn("document visibility", context)


    def test_batch_09_context_loops_learning_contract_cro_cost_regressions(self):
        """Guard batch 09's current-context, privacy, experiment and cost fixes."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")
        budget = read("context-budget")
        self.assertIn("non-symlink", budget)
        self.assertIn("100 * 1024 * 1024", budget)
        self.assertIn("native runtime command", budget)
        loop = read("continuous-agent-loop")
        self.assertIn("maximum iteration count", loop)
        self.assertIn("wall-clock deadline", loop)
        self.assertIn("kill switch", loop)
        self.assertIn("Do not automatically approve/merge", loop)
        legacy = read("continuous-learning")
        self.assertIn("DEPRECATED", legacy)
        self.assertIn("Do not newly install", legacy)
        learning = read("continuous-learning-v2")
        self.assertIn("observation.enabled", learning)
        self.assertIn("observer.enabled", learning)
        self.assertIn("sends sampled observation text", learning)
        self.assertIn("Secret redaction is heuristic", learning)
        self.assertNotIn("Hooks fire **100% of the time**", learning)
        contract = read("contract-first")
        self.assertIn("allowlisted repository paths", contract)
        self.assertIn("pinned generators", contract)
        self.assertIn("runtime schema validation", contract)
        commit = read("conventional-commit-review")
        self.assertIn("redact secrets", commit)
        self.assertIn("secret scan", commit)
        cro = read("conversion-rate-optimization")
        self.assertIn("minimum detectable effect", cro)
        self.assertIn("sample-ratio mismatch", cro)
        self.assertIn("Google Optimize was sunset", cro)
        self.assertNotIn("35% of users leave", cro)
        self.assertNotIn("25% of abandonment", cro)
        allocation = read("cost-allocation-analysis")
        self.assertIn("excludes taxes, shipping, and other costs", allocation)
        self.assertIn("causal drivers", allocation)
        self.assertIn("actual processor statement", allocation)
        self.assertNotIn("typically $3–$8/unit", allocation)
        llm = read("cost-aware-llm-pipeline")
        self.assertIn("claude-opus-5-6", llm)
        self.assertIn("atomic reservation", llm)
        self.assertIn("integer", llm)
        self.assertNotIn("Pricing Reference (2026)", llm)
        tracker = read("cost-tracking")
        self.assertIn("Stream the JSONL file", tracker)
        self.assertIn("latest valid snapshot", tracker)
        self.assertIn("local timezone", tracker)
        self.assertIn("not necessarily the provider's final invoice", tracker)

        clv2_root = root / "continuous-learning-v2"
        config = json.loads((clv2_root / "config.json").read_text(encoding="utf-8"))
        self.assertFalse(config["observation"]["enabled"])
        self.assertFalse(config["observer"]["enabled"])
        hook = (clv2_root / "hooks" / "observe.sh").read_text(encoding="utf-8")
        self.assertIn("head -c 65537", hook)
        self.assertIn("umask 077", hook)
        self.assertIn("observation.enabled", hook)
        cli = (clv2_root / "scripts" / "instinct-cli.py").read_text(encoding="utf-8")
        self.assertIn("_NoRedirectHandler", cli)
        self.assertIn("must not contain query strings or fragments", cli)
        migration = (clv2_root / "scripts" / "migrate-homunculus.sh").read_text(encoding="utf-8")
        self.assertIn('MODE="dry-run"', migration)


    def test_batch_10_council_coupon_cpp_crosspost_and_fx_regressions(self):
        """Guard batch 10's model independence, commerce, code and treasury safety fixes."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        council = read("council")
        self.assertIn("simulated perspectives", council)
        self.assertIn("not automatically independent", council)
        self.assertIn("separate approval", council)

        multi = read("council-multi-model")
        self.assertIn("0.146.0", multi)
        self.assertIn("0.180.0", multi)
        self.assertIn("does not contain the referenced adapter implementation", multi)
        self.assertIn("fail closed", multi)

        counterparty = read("counterparty-channel-discipline")
        self.assertIn("policy specification", counterparty)
        self.assertIn("not an enforcement mechanism", counterparty)
        self.assertIn("Do not persist raw group/channel content", counterparty)

        coupon = read("coupon-management")
        self.assertIn("crypto.randomInt", coupon)
        self.assertIn("maxAttempts", coupon)
        self.assertIn("findForUpdate", coupon)
        self.assertIn("idempotent", coupon)
        self.assertIn("Shopify Functions", coupon)
        self.assertNotIn("Math.random", coupon)
        self.assertNotIn("POST /v2/coupons", coupon)

        cpp = read("cpp-coding-standards")
        self.assertIn("C++20", cpp)
        self.assertIn("C++23", cpp)
        self.assertIn("std::string_view", cpp)
        self.assertIn("non-owning", cpp)

        cpp_test = read("cpp-testing")
        self.assertIn("AddressSanitizer", cpp_test)
        self.assertIn("ThreadSanitizer", cpp_test)
        self.assertIn("separate configuration", cpp_test)
        self.assertIn("synthetic data", cpp_test)

        cross_sell = read("cross-sell-upsell-engine")
        self.assertIn("server-side", cross_sell)
        self.assertIn("randomized holdout", cross_sell)
        self.assertIn("anti-dark-pattern", cross_sell)
        self.assertNotIn("10–30% incremental revenue", cross_sell)
        self.assertNotIn("REBUY_API_KEY", cross_sell)

        crosspost = read("crosspost")
        self.assertIn("exact content", crosspost)
        self.assertIn("destination account", crosspost)
        self.assertIn("explicitly approves", crosspost)

        csharp = read("csharp-testing")
        self.assertIn(".NET 10", csharp)
        self.assertIn("xUnit v3", csharp)
        self.assertIn("commercial-use licensing", csharp)
        self.assertIn("EF Core InMemory", csharp)
        self.assertIn("Testcontainers", csharp)

        fx = read("currency-hedging-management")
        self.assertIn("no universal annual-revenue threshold", fx)
        self.assertIn("IFRS 9", fx)
        self.assertIn("IAS 21", fx)
        self.assertIn("I am not a financial advisor", fx)
        self.assertNotIn("$500,000", fx)
        self.assertNotIn("Hedge at least 50%", fx)



    def test_batch_12_commerce_finance_fraud_and_privacy_safety(self):
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        ap = read("accounts-payable-management")
        self.assertIn("out of band", ap.lower())
        self.assertIn("maker-checker", ap)
        self.assertNotIn("$500–$5,000: AP Manager approval", ap)

        coupons = read("coupon-management")
        self.assertIn("explicit human approval", coupons)
        self.assertIn("maximum liability", coupons)

        pricing = read("dynamic-pricing")
        self.assertIn("recommendation-only", pricing)
        self.assertIn("pending_review", pricing)
        self.assertNotIn("await platformApi.updatePrice(product.id, priceCents)", pricing)

        fraud = read("fraud-detection")
        self.assertIn("automatic cancellation only when the merchant has explicitly approved", fraud)

        privacy = read("gdpr-ecommerce")
        self.assertIn("no universal 7-year rule", privacy)
        self.assertIn("without undue delay", privacy)
        self.assertIn("generally within one month", privacy)

    def test_batch_13_payment_replay_and_action_approval_regressions(self):
        """Guard payment replay handling and enforceable human approval boundaries."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        payment = read("agent-payment-x402")
        self.assertIn("claim each verified authorization atomically", payment)
        self.assertIn("before the handler runs", payment)
        self.assertIn("not proof that settlement succeeded", payment)
        self.assertIn("timeout/expiry semantics", payment)

        hardening = read("agent-security-hardening")
        self.assertIn("real handler must derive the authenticated principal", hardening)
        self.assertIn("reject missing, expired, replayed, or mismatched approval", hardening)
        self.assertIn("model's claim that the user approved", hardening)


    def test_batch_15_autonomy_and_team_orchestration_boundaries(self):
        """Guard merge authorization and scheduled-agent read/write scope."""
        root = ROOT / "skills"
        team = (root / "team-agent-orchestration" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Technical readiness is not merge authorization", team)
        self.assertIn("must not approve its own work", team)
        self.assertIn("enforce its assigned scope", team)

        harness = (root / "autonomous-agent-harness" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("read-only credentials", harness)
        self.assertIn("Ask an authorized human before posting comments", harness)
        self.assertIn("Do not infer permission to read private communications", harness)
        self.assertIn("explicitly approved that storage", harness)

    def test_batch_11_migration_deployment_marketing_and_lockout_safety(self):
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        migrations = read("database-migrations")
        self.assertIn("corrective forward migration", migrations)
        self.assertIn("do not run a DOWN migration as the default production rollback", migrations)

        deployment = read("deployment-patterns")
        self.assertIn("does not guarantee zero downtime", deployment)
        self.assertIn("graceful connection draining", deployment)

        marketing = read("email-marketing-automation")
        self.assertIn("suppression", marketing)
        self.assertIn("explicit human approval", marketing)
        self.assertRegex(marketing.split("---", 2)[1], r"(?m)^risk: high$")
        self.assertNotIn("achieving 3–5x higher open rates", marketing)

        account = read("account-security")
        self.assertIn("denial-of-service risk", account)
        self.assertIn("installed Wordfence version", account)
        self.assertNotIn("lock out after 4 failures, lock for 20 minutes", account)


    def test_batch_16_webhook_and_mcp_security_boundaries(self):
        """Guard durable webhook delivery and per-tool MCP authorization."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        webhook = read("webhook-architecture")
        self.assertIn("Return 2xx only after that transaction commits", webhook)
        self.assertIn("unique constraint", webhook)
        self.assertIn("durably enqueued", webhook)
        self.assertIn("check-then-insert", webhook)

        shopify = read("shopify-webhooks")
        self.assertIn("Return 2xx only after the receipt and queue record are committed", shopify)
        self.assertIn("concurrent deliveries", shopify)
        self.assertIn("Do not send customer data to marketing", shopify)

        mcp = read("mcp-server-patterns")
        self.assertIn("inside each tool handler", mcp)
        self.assertIn("verifiable, unexpired, single-use approval", mcp)
        self.assertIn("cross-tenant access", mcp)
        self.assertIn("Transport authentication alone does not authorize", mcp)


    def test_batch_17_scraper_and_stripe_production_boundaries(self):
        """Guard unattended scraping and payment side-effect integrity."""
        root = ROOT / "skills"
        read = lambda skill: (root / skill / "SKILL.md").read_text(encoding="utf-8")

        scraper = read("data-scraper-agent")
        self.assertIn("DNS rebinding", scraper)
        self.assertIn("Disable redirects by default", scraper)
        self.assertIn("contents: read", scraper)
        self.assertIn("Do not grant repository write access", scraper)
        self.assertIn("Provider free tiers, model IDs, rate limits, and prices change", scraper)
        self.assertNotIn("?key={api_key}", scraper)

        stripe = read("stripe-integration")
        self.assertIn("Recalculate the payable amount from the persisted order", stripe)
        self.assertIn("Stripe idempotency keys", stripe)
        self.assertIn("unique constraint", stripe)
        self.assertIn("Return 2xx only after the receipt and job are committed", stripe)
        self.assertIn("late payment-failed event", stripe)
