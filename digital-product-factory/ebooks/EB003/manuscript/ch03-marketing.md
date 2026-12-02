# Chapter 3: Marketing Workflows

Marketing workflows create many drafts from few facts. The risk is volume without accuracy: claims drift, statistics appear that no one verified, and tone becomes generic. Each workflow below uses only the facts you supply and ends with a review that checks claims against those facts. Strategy and channel planning are covered in *Small Business Marketing with AI*.

## 21. Blog outline from a keyword brief

**When:** you have a keyword list and need a structure for an article.
**Steps:** 1) Paste the keyword list and your three key points. 2) Ask for an outline with headings and the points under each. 3) Remove any heading that does not answer a question your customers ask.
**Check:** every heading maps to one of your supplied points or a question you have collected from customers.
**Measure:** hours from brief to a published draft.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create an article outline using these keywords and key points only: Keywords: [paste]. Key points: [paste]. Give 5–7 headings with two sub-points each. Do not add facts. Mark any heading that has no supplied point as "NEEDS POINT".
```

## 22. Product description from a specification sheet

**When:** you add a product and the description is missing or copied.
**Steps:** 1) Paste the specification sheet. 2) Ask for a description of 60–90 words in plain language. 3) Check each number against the sheet.
**Check:** every number and material name appears in the sheet exactly.
**Measure:** number of product pages with a complete description.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a product description of 60–90 words from this specification sheet only. Use plain language. Every number must appear exactly as in the sheet. No superlatives. Sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 23. Social posts from one update

**When:** you have one news item and need posts for three channels.
**Steps:** 1) Paste the update. 2) Ask for one post per channel with the length limit. 3) Choose one post and edit it for your voice.
**Check:** all facts match the update; no date or offer is added.
**Measure:** posts published per week and the time per post.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this update, write three posts: a 280-character post, a 120-word post, and a single-sentence caption. Use only facts in the update. Update: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## 24. Newsletter draft from an update list

**When:** you send a monthly newsletter from a list of updates.
**Steps:** 1) Paste the updates with dates. 2) Ask for a draft with sections in the order you choose. 3) Check every date against your calendar.
**Check:** every item in the draft appears in the list; dates are copied exactly.
**Measure:** newsletter open rate and click rate, from your email tool, against the previous three issues.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a newsletter with these sections in order: Opening (2 sentences), Updates (one paragraph per item), Next date. Use only the items below with their dates. Items: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 25. Ad copy variants within limits

**When:** you test ad headlines and descriptions.
**Steps:** 1) Give the character limits and the offer facts. 2) Ask for five headline and five description variants. 3) Check each variant's length with a counter before use.
**Check:** no variant makes a claim outside the offer facts; length limits are met.
**Measure:** click-through rate per variant, once the platform has enough impressions.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write 5 headlines (max 30 characters each) and 5 descriptions (max 90 characters each) for this offer. Use only these facts: [paste]. Count the characters for each line and show the count.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 26. Keyword relevance check

**When:** you have a keyword list from a tool and need to remove irrelevant terms.
**Steps:** 1) Paste the keywords and a short description of what you sell. 2) Ask for each keyword marked relevant, unclear or irrelevant, with a reason. 3) Decide yourself on the unclear ones.
**Check:** no search volume or cost figure is added by the tool unless it came from your export.
**Measure:** share of keywords kept after review.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I sell: [one-sentence description]. For each keyword below, mark RELEVANT, UNCLEAR or IRRELEVANT, with a one-line reason. Do not add search volumes or costs. Keywords: [paste]
```

## 27. Image alt text

**When:** you publish images that need descriptive alternative text.
**Steps:** 1) Describe each image in one line yourself. 2) Ask for alt text of up to 125 characters based on that description. 3) Confirm the alt text against the image.
**Check:** alt text describes what is visible in the image and does not add content.
**Measure:** share of images with alt text, checked in your content list.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write alt text of up to 125 characters for each image description below. Describe only what the description states. Do not add interpretation. Descriptions: [paste]
Return the answer as short labelled sections, in plain text.
```

## 28. Landing page section rewrite

**When:** a page section is unclear or too long.
**Steps:** 1) Paste the section. 2) Ask for a version half the length with the same facts. 3) Compare the two and keep the facts in both.
**Check:** the list of facts in the original matches the list in the rewrite.
**Measure:** bounce rate on the page before and after, over the same period.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite this section to half its length. List the facts in the original first, then write the rewrite using every listed fact and no new facts. Section: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 29. Review response drafts

**When:** customers leave reviews that need a reply.
**Steps:** 1) Paste the review. 2) Ask for a reply under 80 words that thanks, addresses any concern with a stated policy, and offers an offline channel for complaints. 3) Post after your check.
**Check:** no reply admits fault or offers compensation unless your policy states it; complaints are escalated (see *Using AI in Your Small Business*, Chapter 8).
**Measure:** response time to reviews and the number of repeat complaints.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reply to this review in under 80 words. Thank the reviewer. If a concern is raised, refer to this policy only: [paste policy or NONE]. Do not admit fault or offer compensation unless the policy says so. Review: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 30. Campaign results summary

**When:** a campaign ends and you need a one-page summary.
**Steps:** 1) Paste the campaign figures exported from the platform (spend, impressions, clicks, enquiries). 2) Ask for a summary with the arithmetic shown for each rate. 3) Check each rate yourself.
**Check:** all rates are recalculated from the supplied numbers; any missing figure is marked missing.
**Measure:** cost per enquiry, calculated from your figures.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these campaign figures, produce: cost per click, click-through rate, cost per enquiry (show arithmetic). If a figure is missing, write "MISSING". Do not compare with any benchmark. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```
