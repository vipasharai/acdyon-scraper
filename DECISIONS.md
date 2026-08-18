# Architectural Decisions (DECISIONS.md)

### 1. Detection Surface — What Gives Automated Clients Away
Automated scrapers are typically flagged on platforms by:
* Uncontrolled request frequency and uniform interval cadences.
* Missing standard browser headers (`User-Agent`, `Accept-Language`).
* Immediate retries upon encountering HTTP 429 (Too Many Requests).
* Layout drift triggering silent empty responses.

**Our Mitigation:**
Controlled request rate (350–650ms jitter delay) → Timeout handling → Backoff logic → Circuit breaker auto-tripping → Secondary fallback stream.

### 2. Ingestion Strategy & Plan B Failover
* **Approach:** The system avoids browser automation entirely because the selected public feeds provide structured access. This reduces parser complexity, memory leaks, and brittle DOM dependencies.
* **Request Pacing:** The demo uses controlled request pacing rather than aggressive rotation. If a source starts rate-limiting, the client backs off and the circuit breaker prevents repeated requests.
* **Plan B Cascade:**
  `Primary Source` → `Failure / 429?` → `Exponential Backoff` → `Circuit Breaker Opens` → `Secondary / Cached Stream`

### 3. Resilience, Drift & Zero-Record Tripwires
* **Schema Enforcement:** Strict Pydantic contracts validate all fields (Title, Company, Location, URL, Tags).
* **Zero-Record Tripwire:** If an HTTP 200 response yields 0 parseable listings, the system raises an immediate schema-drift alert rather than saving an empty dataset.

### 4. Ethical Boundaries & Operational Constraints
* Target publicly available listings only; never bypass login/authentication walls.
* No scraping of personal candidate profiles or sensitive user data.
* Respect `robots.txt` disallows and maintain request rates under 1 req/sec.
* Prefer public API/RSS endpoints where available.

### 5. AI Usage & Verification Audit
* **AI Assistance:** Accelerated initial HTML layout and boilerplate Pydantic schema typing.
* **Personally Written & Verified:** Built the circuit-breaker state logic, HTTP 429 fault-injection engine in Chaos Lab, and telemetry event logging.

---

### 6. Bonus Round — Hidden Verification Easter Egg
* **UI Trigger:** A client-side keyboard listener is embedded directly into the telemetry interface.
* **How to Test:** Focus anywhere on the live dashboard page and type `acdyon` sequentially on your keyboard.
* **Behavior:** Automatically launches the interactive animated **Senior Ingestion Engineer Verification Badge** with live latency telemetry status.
