# 5. Rent, own or outsource

Begin with a hosted service. Later you may want to run the voice stack yourself, or even sell it to other companies. This chapter is about noticing when that time has come.

## What each route asks of you

**Renting a hosted platform.** Vapi and Retell AI are examples. You maintain the prompt, the tools and the guard. A first live call is days away. The danger is running into a limit that you have no power to change.

**Owning a stack built on a framework.** LiveKit Agents and Pipecat are examples. To the list above, add audio, scaling and being on call. Allow weeks for a first live call. The danger is that each outage is yours to fix.

**Offering a product to many tenants.** Here the platform is your own. On top of everything so far come billing and keeping clients apart. Allow months. The danger is that you now run a software company.

**One duty never moves.** Whichever route you take, consent checks belong to you, since a platform cannot know what was written on your form. Host [the dial guard](../examples/dial-guard.py) in your own code and make it approve each dial request before the vendor sees it.

## Prices to plan with

These are published list prices in US dollars from November 2026. They change, so follow the link before you set a budget.

- [Vapi](https://vapi.ai/pricing): hosting is 0.05 a minute, with models charged on top. One more simultaneous call is 10 a month.
- [Retell](https://www.retellai.com/pricing): voice agents range from 0.07 to 0.31 a minute. Batch calling adds 0.005 for each dial. One more simultaneous call is 8 a month.
- [Twilio](https://www.twilio.com/en-us/voice/pricing/us): outbound calls in the US are 0.014 a minute.
- [LiveKit Cloud](https://livekit.com/pricing): around 0.048 a minute for a typical agent, everything included.

Outbound work brings two charges of its own. The first is **capacity**. Campaigns arrive in waves, and the bill follows the highest one. The second is **calls nobody picks up**. Each is cheap, but they add up.

### How many lines do you need?

```
lines in use = calls started each hour x average length in minutes / 60
```

**Hypothetical:** you want to start 300 calls in one hour. Counting the unanswered ones, they last 1.2 minutes on average. So 300 x 1.2 / 60 = 6 lines. Calls cluster, so double it to 12. Now ask how many transfers your team could handle at that rate, because people usually run out before lines do.

## Finding the tipping point

```
monthly minutes to break even = fixed monthly cost of owning / (hosted rate - own rate)
```

The calculator takes your numbers:

```bash
python examples/rent-or-own.py --rent 0.11 --own 0.05 --fixed 6000 --build 25000 --months 12
```

The inputs shown are assumptions. They put the tipping point at 100,000 minutes a month. Recover a 25,000 build over one year and it climbs to roughly 134,700.

Be suspicious of your fixed cost, as this is where estimates fail. Servers and monitoring are the obvious parts. A share of an engineer's time belongs there too, and so does cover on holidays and at night. We show our reasoning in [the thresholds between voice agent levels](https://hexpilotai.com/blog/three-levels-ai-voice-agents-build-vs-buy).

One phone call comes before any building work. Ask the vendor you have now about volume pricing, which can shift the tipping point more than your engineers could.

## Good reasons to ignore the arithmetic

An early move makes sense when at least one of these is true:

- You must tune turn-taking further than the platform's settings go.
- The language or carrier you require is not supported.
- Recordings may never be stored by an outside company.
- You have signed a contract that fixes the processing region for audio, and the vendor is not there.

Wanting "more control" does not qualify. Say which control you mean, and how the person on the phone would notice. Our [side-by-side of hosted and self-hosted voice stacks](https://hexpilotai.com/blog/vapi-vs-retell-vs-self-hosted-voice-stack) is useful for checking that kind of claim.

## Interviewing a vendor

1. May our own API have the last word on whether each call goes ahead?
2. If we hit stop, what becomes of the calls still queued?
3. Will people always see a number that belongs to us?
4. What is the retention period for recordings, and is it ours to choose?
5. Do reports separate rejected calls, unanswered calls and voicemail?
6. Will you sign the data agreements that apply in our sector?
7. Can you help us "improve answer rates" through number rotation? Be wary of anyone who says yes.

You can verify the second answer yourself in the trial. Line up 50 calls to phones you own, hit stop, and see how many still come through.

## Having it built for you

Perhaps you would sooner pay for a finished service. Then make every supplier, and that includes [HexPilot AI](https://hexpilotai.com/solutions/outbound-ai-voice-agent), demonstrate three things: how consent is checked, how suppression works, and what happens on a call when the person refuses. A demo full of eager buyers leaves out what matters most. To compare ways of working, see [the stages of our projects](https://hexpilotai.com/process).

Next: [results and oversight](06-results-and-oversight.md).
