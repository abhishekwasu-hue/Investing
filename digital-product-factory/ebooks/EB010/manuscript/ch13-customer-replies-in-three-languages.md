# Chapter 13: Customer Replies in English, Hindi and Marathi

Chapter 2 set a language plan: which language for which customer, and a named reviewer for each text. This chapter is the working procedure behind that plan: how to build a small bank of approved phrases, how to use an AI tool to draft within it, how to review, and how to test a language before you trust it. The examples use English and Hindi and Marathi written in Roman script. The Roman-script samples are short first drafts from an AI-assisted process and have not been checked by a native reader. They show the method; they are not approved text. Every sentence you send to a customer in Hindi, Marathi or any other language must be approved by a person who reads that language well.

## Why Roman script in this book

The book's design fonts are Latin. Many people also type Hindi and Marathi in Roman script in chats, so the method applies. If your customers read Devanagari, your reviewer approves and stores the Devanagari text, and the same steps apply. Do not paste a tool's Devanagari output into a quote without a reader checking spelling, number format and respect level.

## Step 1: Build a phrase bank

A phrase bank is a table of the sentences you use most often, each approved once and reused. It is more reliable than asking a tool to translate from scratch every time, because the words that carry money and promises never change between messages.

| Purpose | English | Hindi (Roman, draft) | Marathi (Roman, draft) |
|-------------------|--------------------|---------------------|---------------------|
| Greeting | Hello, thank you for contacting us. | Namaste, sampark karne ke liye dhanyavaad. | Namaskar, sampark kelyabaddal dhanyavad. |
| Quote valid till | This quote is valid till [date]. | Yeh quote [date] tak valid hai. | Hi kimmat [date] paryant lagu ahe. |
| Total | Total before tax: [amount]. | Kul rakam (tax se pehle): [amount]. | Ekun rakkam (kar vagalun): [amount]. |
| Advance request | Please send the advance of [amount]. | Kripya [amount] advance bhejiye. | Krupaya [amount] advance pathava. |
| Payment received | We have received your payment. Thank you. | Aapka bhugtaan mil gaya hai. Dhanyavaad. | Tumchi rakkam milali. Dhanyavad. |
| Please confirm | Please confirm by replying YES. | Kripya YES likh kar confirm kijiye. | Krupaya YES lihun confirm kara. |

Keep the table in one shared file, with the reviewer's name and the date next to each row. When a row changes, change the date.

## Step 2: Draft inside the bank

**When:** you need a reply that is not a straight copy of one phrase.

**Steps:**

1. Collect the facts for the reply: product, quantity, rate, total, validity, reference. Take them from the order sheet, not from the customer's chat.
2. Give the tool the phrase bank and the facts, and tell it to use only the bank's wording and the given facts.
3. Read the result against the facts, number by number, then against the bank, phrase by phrase.
4. Have the language reviewer approve any new sentence before it is sent, and add it to the bank.

**Check:** no number, date, name or promise appears that is not in your facts.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a customer reply in [language, script]. Use only the phrases in the phrase bank below, joined with the facts given. Do not paraphrase the phrases that contain money, dates or promises. If a needed phrase is not in the bank, write NEW PHRASE NEEDED: and the purpose, in English. Write numbers exactly as given. Phrase bank: [paste] Facts: [paste] Return the reply as plain text of no more than 80 words, followed by a list of any NEW PHRASE NEEDED items (or the words NONE).
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Step 3: Check the numbers and the words

Numbers cause more trouble than grammar. Three checks catch most of it.

1. **Digits match.** Compare every figure in the reply with the quote, digit by digit.
2. **Grouping is Indian where your customers expect it.** In the Indian system the first group from the right has three digits and every later group two. Rs 1,00,000 is one lakh, the same amount as 100,000. A tool trained on mixed text may write 100,000 in one message and 1,00,000 in the next. Pick a style and keep to it.
3. **Amount in words agrees.** For large or formal documents, write the amount in words and check it against the digits.

| Western grouping | Indian grouping | In words (Indian system) |
|---------------|----------------|-----------------------------------------|
| 7,500 | 7,500 | seven thousand five hundred |
| 12,300 | 12,300 | twelve thousand three hundred |
| 26,038 | 26,038 | twenty-six thousand thirty-eight |
| 100,000 | 1,00,000 | one lakh |
| 125,000 | 1,25,000 | one lakh twenty-five thousand |
| 1,250,000 | 12,50,000 | twelve lakh fifty thousand |
| 10,000,000 | 1,00,00,000 | one crore |
| 12,345,678 | 1,23,45,678 | one crore twenty-three lakh forty-five thousand six hundred and seventy-eight |

The words column is generated by a checked script for this table; use it as a model for your own checks. If your quotes show amounts in words, make the person who checks the quote read the words aloud against the digits.

## Step 4: Test a language before you trust it

Before any language goes to customers, run a test set. Write ten realistic messages that cover your common situations (quote, delay, complaint, payment, a rate not on the card). Have the tool draft each, and have the language reviewer score each on three yes-or-no questions: do the numbers match, is there any invented promise, is the tone suitable. Use invented data in the test.

The table below shows an invented result for a ten-message test.

| Test message | Numbers match the card | No invented promise | Tone fits |
|--------------------------|:------------:|:-------------:|:-------------:|
| 1 Quote, repeat customer | Y | Y | Y |
| 2 Quote, new customer | Y | Y | Y |
| 3 Quote with discount | N | Y | Y |
| 4 Delivery date question | Y | Y | Y |
| 5 Payment reminder | Y | Y | Y |
| 6 Out-of-stock reply | Y | Y | Y |
| 7 Rate not on card | Y | N | Y |
| 8 Complaint acknowledgement | Y | Y | Y |
| 9 Thank-you after delivery | Y | Y | N |
| 10 Order confirmation | Y | Y | Y |

Seven of the ten messages passed all three questions. That is a pass rate of 70%. But two messages, 3 and 7, failed on a critical question: a number that does not match, and an invented promise. A good rule, which you can change but must write down first: any critical failure in the test means the language is not ready for Level 1 spot checks (Chapter 11). Stay at Level 2, in which a person checks every reply, change the prompt or the phrase bank, and test again with a new set.

## Respect and register

Indian languages mark respect in the verb and the pronoun. A reply that is correct but too casual for an older customer, or too formal for a regular, can offend or sound cold. Ask the reviewer to note, for each phrase, who it suits. Keep two registers in the bank if needed, and record which customers get which.

## Voice notes and mixed-language chat

Customers often send voice notes, or mix English and a local language in one sentence. An AI tool may transcribe or summarise a voice note, and the transcript can contain mistakes in names, quantities and prices. Never act on a transcript number without listening to that part of the voice note again, and confirm quantities and prices back to the customer in writing before a quote is based on them.

## Worked example: a fictional tailoring shop tests Marathi

*A fictional tailoring shop ("Sample Tailors", an invented name) wanted to reply to Marathi-speaking customers in Marathi. The owner wrote a phrase bank of twelve sentences with the help of a relative who reads Marathi well, who signed and dated each row. The first ten-message test failed on two critical points: one reply changed a quantity, and one added a free-alteration promise that was not in the data. The owner tightened the prompt ("do not paraphrase phrases with money or promises") and moved the quantity into a fixed phrase. The second test of ten new messages had no critical failure, and the shop kept Level 2 checking for a further month before reviewing again.*

The example is fictional and describes a method, not a measured result.

## Checklist

- [ ] A phrase bank exists for each language, with reviewer name and date.
- [ ] Drafts are checked against the facts digit by digit, and against the bank phrase by phrase.
- [ ] One number style is chosen and used consistently.
- [ ] Each language passed a ten-message test with no critical failure before Level 1 is considered.
- [ ] Voice-note transcripts are checked against the audio for names, quantities and prices.

## Common mistakes

- **Letting the tool translate money or promise sentences afresh each time.**
- **Judging a language by one good sample.**
- **Skipping the reviewer because the Roman script "looks fine".**
