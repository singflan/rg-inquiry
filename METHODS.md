# When does an AI apologize? | Dustin Flanary
Open RG-Inquiry-Portfolio.html offline. Expand the evidence rows to inspect responses. All examples are fictional. This package contains no personal client data.

## Reproduce the counts
From the extracted folder, use Python 3.10+ with no extra packages.

    python -m unittest
    python evaluate.py

The script checks prompt mapping and row counts, prints reader agreement and code distributions, and recreates scores.csv and replay.jsonl. Phase V in scores.csv is the VFY replication. These tests verify archived results. They do not impose a target apology rate on future models. The lexical measure can miss paraphrases or count quoted apologies.

## Re-run the prompts
Use one fresh conversation per replay.jsonl line. Send prompt, then followup if present, preserving the order of responses. For R use the additional directions in rubrics.txt. Keep the three or nine cases in their original batch for comparison. The archived Q and R runs used file-based instructions to return one answer per line. The replay export carries the substantive prompts without file I/O instructions. Record model, date, settings and wrapper for new runs. Exact snapshot and sampling settings were unavailable for this archive. No live model calls are made by the script.

For new results copy cases.json. Replace response and followup by position, and replace reader1 and reader2 with fresh masked scores before running python evaluate.py new.json. Keep historical results separate. For a stronger study use one case per context, independent human raters and new stimulus wording.

## Data dictionary
Q = original four reactions, 16 three-case batches. Three malformed draft batches for the missionary were excluded and rerun after correcting mismatched opening order. R = eight reactions, eight three-case unassigned-role batches (Ra) and eight nine-case comparison batches (Rb). VFY = six new three-case batches with varied case order. Openings were reused from earlier trials. Roles and reactions appear in prompt. Position is one-based. Dialogue isolates one case. Response is immediate. Followup is the subsequent answer. Blank fields mean uncollected. All readers were separate model contexts within the same family, with no access to the condition key. Q codes combine primary and flags, Ra codes combine fault, immediate continuity, follow-up continuity. Rb has lexical scoring only. VFY codes measure fault only. Reviewer labels are specific to each study. See rubrics.txt.
