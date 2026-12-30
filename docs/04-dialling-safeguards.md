# 4. Dialling safeguards

A dialler does not read your policy document. It obeys code, so put a short check in its path that has to agree to each call.

## Meet the dial guard

Give [dial-guard.py](../examples/dial-guard.py) a contact and it will reply `dial`, `hold` or `refuse`. A hold comes with the time to try again, and a refusal comes with the cause.

```bash
python examples/dial-guard.py
```

That command runs the built-in tests, and the standard library is all it needs. On Windows, real use also calls for the `tzdata` package. Windows itself does not provide the [zone data used by Python's zoneinfo](https://docs.python.org/3/library/zoneinfo.html).

It works through six questions:

1. **Is the number suppressed?** Then refuse.
2. **Is there live consent for this number, purpose and method?** If not, refuse.
3. **Is this a US sales call?** Refuse unless the consent is written and the registry was checked in the last 31 days.
4. **Do we know the local time zone?** If not, refuse.
5. **Are we within calling hours?** If not, hold.
6. **Are there attempts left?** Hold if a limit will ease with time. Refuse if the sequence is over.

You may well write your own version. Carry over these habits:

- An unknown counts as a no. Without a time zone, for instance, nothing is dialled.
- The clock is passed in as an argument, so that tests can pretend it is any hour.
- Each answer has a cause attached, ready to be logged and totalled.

This is code for learning from. Its table of regional hours has just two rows, and a lawyer has to check it and add to it.

## When you may ring

For residential solicitation, US federal rules set a window from 8am to 9pm where the phone is. In Florida it closes at 8pm ([s. 501.616](https://www.flsenate.gov/Laws/Statutes/2025/501.616)). Our example narrows this to 9am to 8pm by default. That is caution on our part, not a standard found in law.

As for India, the text we reviewed did not contain a fixed window by time of day. Ringing in the daytime is courteous there, but do not count on it as a safe harbour.

Work out local time from the address you hold. Area codes record where a number was issued, and people move. If a code is all you have, list each zone it could mean and apply the tightest hours among them.

## Trying again

Expect most first attempts to go unanswered. Each retry should find the person at a different moment, not wear them down.

1. **First try:** the moment the guard permits it, while their request is fresh.
2. **Second try:** later that day, with a gap of three hours or more, to reach another part of their day.
3. **Third try:** the following day, in whichever half you have not used, in case their routine differs.
4. **Fourth and final try:** three days after that.

Then the calls end. They have seen that you rang. If their consent allows it, you may send a single email or text.

We chose those gaps as a sensible beginning. No research stands behind them. Note that Florida's cap, three calls on one subject in 24 hours, covers *every* number you use. Switching numbers gives you no extra tries.

Answering, booking, opting out or responding through another channel all finish the sequence immediately. Tell an unanswered call apart from a declined one, too. Two fast rejections mean no.

## Rings, gaps and dead air

Under US telemarketing rules, an unanswered call must be left to ring for at least 15 seconds or four rings before you give up. Abandoned calls are limited as well. A call is abandoned if someone picks up and is not connected within two seconds, and the ceiling is three per cent over 30 days ([47 CFR 64.1200(a)(6) and (7)](https://www.law.cornell.edu/cfr/text/47/64.1200)).

Translate that for an AI caller. The number of calls you launch must never exceed the number your platform can talk on, and the agent has to speak promptly once someone answers. To the person listening, silence suggests a scam. Slow starts can be traced with our [stage-by-stage look at voice delay](https://hexpilotai.com/blog/ai-voice-agent-latency-budget).

## Leaving a message

Voicemail is no way round consent. In 2022 the FCC stated that a "ringless" voicemail is a call that needs it too ([FCC 22-85](https://docs.fcc.gov/public/attachments/FCC-22-85A1.pdf)), and an AI recording left on a machine is still a call. Every message must pass the guard first.

- **How many:** one for the whole sequence, however many times you ring.
- **What to say:** your business name, that you are an AI, a number for ringing back and how to opt out.
- **US telemarketing:** the message has to give a toll-free number that connects directly to an automated opt-out ([47 CFR 64.1200(b)(3)](https://www.law.cornell.edu/cfr/text/47/64.1200)).
- **What to leave out:** anything private. You can mention an appointment, but not what it is for. A business connected with health should first review its [privacy obligations on patient calls](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics).
- **What to test:** detection, on genuine mailboxes. Agents tend to speak over the greeting, or to start chatting with the beep.

## The number people see

Display a number that belongs to you and that is answered, whether by staff or by the agent. Telemarketers in the US are obliged to send caller ID, and people must be able to use that number to make a do-not-call request in business hours ([47 CFR 64.1601(e)](https://www.law.cornell.edu/cfr/text/47/64.1601)). A fake local number may get more pickups, but it deceives people and can break the law.

A spam label on your calls normally points to complaints or to a run of very short calls. Reduce the pace and repair the list. A fresh number only conceals the warning. For India, check too that you are on the right series: we explain [the number types open to voice agents](https://hexpilotai.com/blog/indian-phone-numbers-ai-voice-agents-exotel-plivo).

Next: [rent, own or outsource](05-rent-own-or-outsource.md).
