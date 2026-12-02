# Appendix A: Practical Tutorial

**Tool:** A chat assistant of your choice; data setting checked first. No spreadsheet is used in this tutorial.

**Functions used and their verification:** Not applicable. This tutorial tests the wording of a reply against a policy paragraph.

**1. Business objective.** Draft a reply to a client enquiry using only one policy paragraph, list every fact the reply uses, and escalate questions the policy does not answer.

**2. Required tools.** The tool above only. This tutorial needs no spreadsheet.

**3. Synthetic input preparation.** Synthetic policy paragraph (invented): 'A client may move an appointment up to 24 hours before its start time at no charge. Later changes are charged 50% of the session fee. Refunds are not given for no-shows.' Synthetic enquiry (invented): 'Can I move my session to tomorrow? I am asking 3 hours before it starts.' Second synthetic enquiry for the policy-answered test: 'Can I get a refund for a no-show?' Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Data setting: OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 2 Dec 2026) says: "OpenAI won't train on your workspace's data." The page names no data setting. Check your own workspace settings and record what you see, with the date.
2. Use only the synthetic text above for the first tests. Do not paste real client data until step 1 is recorded.
3. Paste the policy paragraph and the first enquiry into the prompt below.
4. Check every fact in the reply against the policy sentence it comes from (see the checklist format in the prompt).
5. Missing-policy test: delete BOTH rescheduling sentences from the policy (the 24-hour sentence and the 50% late-change sentence), so the policy no longer answers the first enquiry. Run the prompt again. The reply must begin with ESCALATE: and must not guess a fee or time limit.
6. Policy-answered test: paste the second enquiry. The policy answers it (refunds are not given for no-shows), so the reply must decline the refund, cite the policy sentence, and must not escalate. Confirm that the reply does not offer a refund.

**5. Copy-ready prompt.** 
```
Using only the policy paragraph below, draft a reply to the enquiry.
Rules:
- Use only facts that appear in the policy.
- If the policy does not answer the question, begin the reply with ESCALATE: and state the question.
- Do not state any fee, time limit or refund that is not in the policy.
After the reply, output a checklist: one line per fact used, giving the fact and the exact policy sentence it comes from.
Policy: [paste policy]
Enquiry: [paste enquiry]
```

**6. Expected output.** Test 1 (first enquiry): the reply uses the 24-hour and 50% facts, and the checklist cites both sentences. Test 2 (both rescheduling sentences removed): the reply starts with ESCALATE:. Test 3 (no-show refund): the reply declines the refund, cites the policy sentence, and does not escalate. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Not run for this edition. This prompt has not been run against a live AI service, so no actual output is shown. The expected results above are the checks to perform when you run it yourself.

**8. Common errors and edge cases.** The model may add a fact from general knowledge. The checklist exists to catch this: any fact without a matching policy sentence is a failure. Vague policies such as 'usually' produce vague replies: rewrite the policy with a specific rule.

**9. Business implementation guidance.** Keep a fixed policy paragraph under version control. Re-run the three tests after each policy change. A named person checks each reply before it is sent.

**10. Limitations and unverified points.** Not tested with any live model. Model behaviour changes between versions. The policy wording in this tutorial is invented; have your own client-facing policy wording reviewed by a qualified professional before you use it.
