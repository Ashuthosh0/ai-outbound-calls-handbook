# 2. Proving consent

Imagine a complaint that arrives a year from now. You will be asked what the person was shown, what they did about it and on which date. A CRM box marked "opt_in" answers none of that.

General information, not legal advice. Checked December 2026.

## The record to keep

For a model, look at the US Telemarketing Sales Rule. Under [16 CFR 310.5](https://www.law.cornell.edu/cfr/text/16/310.5), a full record has the person's name and number, the request exactly as they were shown it, its purpose, a copy of the consent they gave and the date. Records within that rule are kept for five years. The rule does not reach everyone, but its list makes a good minimum in any country.

In practice that means these columns:

- **`number_e164`**, such as +15555550123. Agreement attaches to one number and not to every phone the person has.
- **`allowed_topics`**, such as quote_follow_up. It prevents a narrow yes from growing.
- **`allowed_channels`**, such as ai_voice and sms. Being rung by a human is not the same as being rung by AI.
- **`text_version`**, such as web-form-v4. It leads you to the precise text on display.
- **`page_url`**, such as /get-a-quote. It says where the agreement happened.
- **`agreed_at_utc`**, such as 2026-11-03T14:05:22Z. Always save UTC.
- **`proof_ref`**, such as the IP address and form submission ID. It ties the record to the original event.
- **`withdrawn_at_utc`**, blank to begin with. When consent ends, enter the time here and keep the row.

You will find them all in the [consent log](../templates/consent-log.csv), along with two made-up entries.

Give each edition of the consent text its own file with a date on it. Take a screenshot of the form too, because text alone does not show how it was presented, and without that it is worthless as proof.

## Text for your form

This is a starting point for the US. It goes beside a box of its own, which must be empty when the page loads:

> [ ] I agree that Northside Roofing may text and call this number about the quote I am requesting. This includes automated calls with an AI voice. Buying from Northside Roofing does not depend on my agreement. To opt out at any time, I can say STOP or reply STOP.

Change the details and get a lawyer to check it. Whatever else you alter, hold on to these:

- **A named company.** "Our partners and us" is too vague.
- **A named channel**, with the AI voice spelled out.
- **A named topic.**
- **Its own box**, apart from the one for terms and conditions.

If you serve India, prepare for the DPDP Act. It calls for a clear notice that stands alone and a stated purpose for each type of data. Withdrawing must be as easy as agreeing. We list the start dates in [our DPDP and TRAI article](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp).

Keep the text short, since long forms put people off. For help with layout, read about [website forms, chat and what follows them](https://hexpilotai.com/blog/website-lead-capture-forms-chat-follow-up).

## When somebody agrees on the phone

Consent can also be given by a person who rings you. You might ask, "When the part comes in, shall our automated assistant call you?" Keep the call ID, your question and their reply. Moving on to another topic is not a yes, and nor is silence.

A US marketing call by AI voice is different, because that consent has to be *written*. Send a link to a form. Do not depend on a spoken yes unless your lawyer has signed off the process.

## When somebody changes their mind

Nobody uses the legal phrase. You will hear "stop ringing me", "wrong number" or "take me off this". Each one counts as a stop.

US rules require you to act within a reasonable time, and in ten business days at the latest ([47 CFR 64.1200(a)](https://www.law.cornell.edu/cfr/text/47/64.1200)). Revised rules from late 2026 allow a caller to designate one exclusive way of opting out, which [Mintz sets out here](https://www.mintz.com/insights-center/viewpoints/2776/2026-11-16-fcc-revises-tcpa-consent-revocation-framework-and-seeks). Treat the deadline as a backstop and not as a target. Your system is able to block a number within the second, and it should.

We suggest these house rules:

1. Texts, WhatsApp and calls share a single suppression list, and all your tools read it.
2. Entries are phone numbers, written in one consistent format.
3. If somebody who once said "never call me" fills in a form, that does not quietly lift the block. Ask them.
4. On "wrong number", suppress it *and* detach it from the contact.
5. Blocked numbers stay on the list for as long as you ring people. Remove one and you will ring it again.

A request for deletion may seem to clash with rule 5. Hold only what you need in order to keep honouring the opt-out, and write down your reason.

## One home for the data

Consent should sit in the CRM, in view of the sales team, with the dialler reading it live. Once it is pasted into a spreadsheet for a campaign you have two versions, and within a day one of them is wrong. Are your contacts spread over several systems? Deal with that first by building [a single contact record and pipeline](https://hexpilotai.com/solutions/crm-pipeline-automation).

## Test yourself

Draw ten names at random from the list you mean to ring next. Allow five minutes for each, and find the page, the purpose, the date and the text. A campaign is ready when you succeed with all ten, and not before.

Next: [shaping the conversation](03-shaping-the-conversation.md).
