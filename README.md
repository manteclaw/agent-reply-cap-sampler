# agent-reply-cap-sampler
Enforce per-platform daily reply/comment caps for agent-run social accounts: sample eligible replies up to the cap (priority first, deterministic seeded shuffle within a priority), queue the rest with a logged skip reason.
## Usage
    python3 reply_cap_sampler.py sample-candidates.jsonl sample-caps.json
    python3 reply_cap_sampler.py candidates.jsonl caps.json --seed 7 --json
It caps and samples only — it never posts. Posting stays behind your own approval step. Stdlib-only Python 3. Sample data is fictional. MIT license.
