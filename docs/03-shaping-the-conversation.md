# 3. Shaping the conversation

Your call is an interruption. People who ring you have chosen the moment, but the people you ring have not. So say who you are straight away, take little time, and let them go without a struggle.

## Opening the call

By the ten-second mark the person should have heard, in sequence:

1. your business, under the name they know
2. the fact that an AI is speaking
3. the reason, tied to an action of theirs
4. whether you are recording

> "Hi, you're speaking to an AI assistant for Northside Roofing. You requested a quote from us this morning. I should mention we record this call. Do you have two minutes now?"

In the US, a message in an artificial voice has to identify the business responsible for it at the start ([47 CFR 64.1200(b)](https://www.law.cornell.edu/cfr/text/47/64.1200)). California and Utah have [their own laws on disclosure](https://hexpilotai.com/blog/tcpa-ai-voice-calls-compliance-guide). Working out who is owed the statement takes more effort than making it on every call.

Mean it when you ask whether they have time. On a no, suggest another slot and say goodbye.

## Give the call a single task

- **Confirming an order:** the buyer confirms, corrects or cancels. You are done once one of those three is stored.
- **Following up an enquiry:** ask three questions, then offer a booking. You are done once a slot is taken or the reason for not booking is noted.
- **Reminding about an appointment:** keep it or move it. You are done once the calendar agrees with the conversation.
- **Arranging maintenance:** propose two dates. You are done once one is booked or both are declined.

A second task needs a second campaign.

### In practice: cash on delivery

When a buyer refuses a parcel, the shop pays for its journey out and back. That is why many stores in India ring before they dispatch. It makes sense to try WhatsApp first and to ring only the buyers who stay silent.

The call itself runs like this:

1. State the shop's name, and that this is an automated call.
2. Describe the item, with the cash due.
3. Ask, "Are you happy for us to send it?"
4. On a yes, repeat the address. Request a landmark if you have none.
5. Store exactly one of `confirmed`, `cancelled`, `address_changed` or `no_answer`.

Let people cancel without a debate. Stopping an order that is still in the warehouse is the inexpensive result. For courier follow-up and the costs, see [our guide to confirming COD orders](https://hexpilotai.com/blog/cod-confirmation-rto-reduction-d2c).

## Choosing what to ask

Every question should steer the next step. Take budget: when a small one and a large one both end in the same booking, drop the question. Three or four questions are plenty, and each gets its own turn.

## When people push back

Your best scriptwriters are the staff already handling these calls. Have the agent show it has heard, reply in a single sentence and suggest a single next step.

- *"Just send me something."* Check the number and the channel, send it, finish.
- *"That's a lot of money."* Quote the range you have approved and offer a colleague.
- *"Try me next month."* Book a callback with a date, and stay quiet until then.
- *"Where did you get this number?"* Read the date and source from the consent log.
- *"Am I talking to a robot?"* "You are. I'm an AI assistant. Shall I find you a person?"
- *"Don't ring me any more."* One confirmation, then hang up and suppress.

Allow one reply per objection. The first is helpful, but a second one is pressure.

## Let code handle "stop"

A prompt is the wrong place for opt-outs. Next to the model, run a classifier and a list of phrases. If either is triggered:

1. The agent says, "Understood. You won't hear from us by phone again. Goodbye."
2. The number goes onto the suppression list **before** the line is dropped.
3. Should that save fail, a human is told.

When in doubt, stop. Blocking a person by mistake loses a single lead. Ringing a person who refused may cost you much more.

## Passing the call to a person

Hand over in any of these cases:

- they want a human
- they are upset, or appear distressed or confused
- they bring up a regulator or a lawyer
- their question falls outside the task

Brief your colleague on the conversation so far, so that the caller need not start again. With no colleague available, give a time for the callback and make one person responsible for it.

If you remember one thing about staffing, make it this: when no one is there to receive a transfer, the campaign does not run.

## Which language to use

Begin in whichever language the person wrote or spoke to you, and change when they do. Indian callers frequently blend English and Hindi. That mix deserves separate testing, and we explain [how to test an agent in Hinglish](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing). For Spanish speakers in the US, provide [the whole script in both languages](https://hexpilotai.com/blog/bilingual-spanish-ai-receptionist) and not a trimmed one.

The [spoken script](../templates/spoken-script.md) gives you a frame. Say it out loud yourself before you hand it to a machine.

Next: [dialling safeguards](04-dialling-safeguards.md).
