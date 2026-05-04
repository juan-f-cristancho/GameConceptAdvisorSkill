# UGI "Two No's Rule" — Reference

**Source:** UGI studio's pre-prototype kill filter, published as a concept meeting framework. Context: a studio that used to prototype everything, shifted to killing 90% of ideas at the concept stage.

## Core principle

Most game ideas are bad — not because teams are untalented, but because an idea that sounds good in a meeting rarely survives contact with the market. Bad ideas don't get better in production; they get more expensive to kill.

**The rule:** 6 questions. If an idea gets more than 2 "No" answers, the idea is killed at the concept meeting. Not later. Not "let's try a quick prototype to see." Right there.

No exceptions.

## The 6 tests

### 1. Market Test — Does anyone care?
**Ask:**
- Who are the top 3 competitors in this space? What is their revenue?
- Is the trend growing or dying?
- Blue ocean or clone-fest?

**Kill signal:**
- No successful competitors at all (possibly means there's no market, not that it's untapped).
- OR: total oversaturation with no clear differentiation angle.

**Calibration notes:**
- A blue ocean with no competitors is suspicious. Ask: why has nobody done this? Is it because nobody wants it, or because it was hard to make until recently?
- Total clone-fest can still be entered with a clear wedge, but the wedge must be named explicitly.

### 2. Hook Test — What's your 5-second pitch?
**Ask:**
- Can you explain the core loop in one sentence?
- What's the USP that isn't just "better graphics"?
- What screenshot or GIF would stop someone scrolling?

**Kill signal:**
- "It's like [Famous Game] but better" — with no further distinguishing claim.

**Calibration notes:**
- The 5-second pitch needs to work on someone who doesn't already love the genre.
- "It's like X but with Y" is fine if Y is specific and interesting. "It's like X but better" is fatal.

### 3. Audience Test — Who's this for?
**Ask:**
- Who is the ideal player? (Be specific. Age range, existing genre preferences, platform habits.)
- What motivates them to play AND to pay?
- iOS or Android? 2-minute or 2-hour sessions?

**Kill signal:**
- "Everyone will love this."

**Calibration notes:**
- Ideal player should be someone you could picture in specific detail — what else they play, what they complain about in those games, what would make them switch.
- Platform and session length are not afterthoughts. A 2-hour PC game has totally different design constraints than a 2-minute mobile game.

### 4. Monetization Test — How do you make money?
**Ask:**
- IAPs, ads, premium purchase, subscription, or hybrid?
- What's typical ARPU for this genre?
- Why would players spend money specifically in this game?

**Kill signal:**
- "We'll figure out monetization later."

**Calibration notes:**
- Calibrate rigor to context. A solo indie with a premium one-time-purchase model can pass this test with a clear price point and comp game. A mobile studio doing F2P needs to have thought harder about ARPU, retention curves, and specific spend moments.
- Monetization model shapes design. Deciding it "later" means designing blind.

### 5. Team Test — Can we build this?
**Ask:**
- Do we have the skills in-house?
- Any major technical risks? (Novel rendering, netcode, procgen, physics, AI?)
- Can we hit the required quality bar with our budget?

**Kill signal:**
- Need to hire 5+ specialists to even start.

**Calibration notes:**
- For a solo dev, this test becomes: can *I* realistically do this in the time I have? Does it require me to learn 3 new disciplines?
- Technical risk is a scale, not a binary. One hard problem is fine; three hard problems stacked together is usually not.

### 6. Gut Check — Do we care?
**Ask:**
- Is the team genuinely excited, or just being polite?
- Can we work on this for 2+ years?
- Does this game *need* to exist?

**Kill signal:**
- Team reaction is "meh."

**Calibration notes:**
- This test is not soft. Games are long. A team that isn't excited at concept will be actively demoralized at month 18.
- The "does this need to exist" question is useful for filtering ideas that are interesting-but-redundant from ideas that genuinely add something.

## How to apply in concept evaluation

1. Run all 6 tests explicitly. For each, record Pass / Concern / No.
2. Count the No's.
3. Report the verdict:
   - **0–1 No's:** Worth exploring further. Address the concerns, move toward prototype.
   - **2 No's:** Hard stop at concept. Fix both or kill.
   - **3+ No's:** Kill it. Don't prototype.
4. For each No, propose what would have to change to turn it into a Pass. Sometimes a small pivot converts two No's into Passes.

## Why this works

Most studios prototype 10 ideas and 9 fail. UGI kills 9 at the concept stage and prototypes the 1 with a real shot. The savings compound: a failed prototype costs ~3 months and $50K. Killing it at the concept meeting costs nothing except a hard conversation.

This is not about being conservative. It is about being honest early.

## Pairing with other frameworks

- The **Hook Test** pairs tightly with MDA: the 5-second pitch usually reduces to the target aesthetic plus the signature mechanic.
- The **Audience Test** pairs with Hedlund's critique of wish fulfilment — "everyone will love this" often hides a lazy wish-fulfilment assumption.
- The **Gut Check** is the one framework-agnostic test. A concept that passes every other test but fails this one will likely ship but demoralize the team.
