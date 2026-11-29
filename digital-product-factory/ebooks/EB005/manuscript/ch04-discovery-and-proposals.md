# Chapter 4: Discovery and Proposals

Discovery is the conversation in which the seller learns what the lead needs, and the proposal is the written version of what the business will do. Most lost sales in small businesses are not lost on price. They are lost because the proposal answers a question the lead did not ask, or because the discovery did not find the real decision. This chapter gives a discovery guide and a proposal structure, and shows how AI can help prepare both without deciding what is promised.

## The discovery guide

A discovery call has five parts:

1. **Context:** confirm what the lead has already told you, in one sentence.
2. **Need:** ask what they want to change, and what happens if nothing changes.
3. **Constraints:** timing, budget range, approvals, and anything they have tried.
4. **Decision:** who decides, what they will compare, and when they decide.
5. **Next step:** agree the next action and its date before the call ends.

Keep notes in the shared record during or immediately after the call. Record the lead's words for the need and the constraints.

## Objection answers with sources

An objection library is a list of the objections you hear, each with a response that can be checked. The response must rely on a fact in your records, a document or a verified page. Write three columns: objection, response, source. If a response has no source, mark it "to be sourced" and do not use it.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these call notes, list each objection the lead raised, in their words, with the date. Group similar objections. For each group, suggest where a response could be sourced from (product document, policy, case record). Do not write the response itself. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## The proposal structure

Use one structure for every proposal:

- **Their situation:** the need in the lead's words.
- **What we will do:** the scope, numbered, with what is excluded.
- **Timeline:** dates or durations from the start date, and what the client must provide to keep the timeline.
- **Price:** the price basis, with the amount as approved.
- **Terms:** payment, changes, cancellation, as in your standard terms.
- **Next step:** one action and a date.

The approver signs off price and terms. The seller drafts the rest.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a proposal in this structure: Their situation, What we will do, Timeline, Price, Terms, Next step. Use only these inputs: discovery notes [paste], scope items [paste], approved price [paste], standard terms [paste]. Mark any missing input as TO CONFIRM. Do not add any scope item or price not listed.
Return the answer as short labelled sections, in plain text.
```

## Follow-up after the proposal

Agree on a follow-up cadence in advance and record it. A common pattern is a check-in on the agreed date, then one further message at a set interval, then a close-out message. Each message refers to something the lead said.

## Hypothetical example

*A hypothetical accounting-software reseller ("Ledgerwise", a fictional name) noticed that proposals lost to competitors often lacked a timeline the client could keep. The team added a "what the client must provide" line to the timeline section. Over the next quarter, the proportion of proposals with a missing client input fell, and the team recorded the change in the log.*

## Checklist

- [ ] The discovery guide is used and notes go to the record.
- [ ] Each objection has a sourced response or is marked to be sourced.
- [ ] Proposals follow the six-part structure.
- [ ] The approver signs off price and terms.

## Common mistakes

- **Proposals that answer the wrong question.**
- **Responses to objections with no source.**
- **Follow-up left to memory.**
