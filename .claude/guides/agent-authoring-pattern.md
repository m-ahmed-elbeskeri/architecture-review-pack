# Agent Authoring Pattern

Use this pattern when updating or extending the availability skill and Copilot agent pack.

## Principles

- Keep the top-level prompt short and role-specific.
- Move reusable process detail into shared reference files.
- Tell the agent when to read those files instead of pasting everything inline.
- Use structured contracts for planning and verification so outputs stay consistent.
- Keep the final answer human-readable even if internal drafts use XML.

## Progressive Disclosure

Recommended layering:

1. Agent or skill metadata: trigger conditions only
2. Main prompt body: role, operating rules, and when to read shared references
3. Shared workflow file: common sequence and routing logic
4. Focused workflow supplements: resiliency checks, service-boundary checks, data-architecture checks, failure-handling checks, ownership checks, tiering checks, SLA checks, risk-management checks, domain-specific guidance
5. Contract file: output shapes
6. XML template file: internal planning and verification scaffolds

This keeps runtime prompts smaller while preserving consistency.

## XML Usage

Use XML when:

- A multi-step plan needs explicit sections
- Specialist delegation needs a stable brief format
- Verification should check must-haves systematically

Do not use XML when:

- The task is simple
- The user only needs a short explanation
- The extra structure adds more ceremony than signal

## File Referral Pattern

Prefer wording like:

- Read `workflow.md` first for broad reviews.
- Read `contracts.md` only when you need an output template.
- Read `xml-templates.md` only when stronger internal structure would help.

This is better than always loading every reference file.
