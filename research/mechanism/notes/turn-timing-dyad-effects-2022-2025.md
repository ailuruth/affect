# Is reply timing specific to the partner? Two studies (read 2026-11-30, for measurement M3's L readout)

## Read

### Cavalcanti & Skantze 2025, "'Dyadosyncrasy', idiosyncrasy and demographic factors in turn-taking" (Interspeech 2025; arXiv:2505.24736)

Read in the HTML version; the PDF did not decode.

**Data.** The Fisher corpus: 10,950 US telephone conversations of up to 10 min, with 11,684 speakers.
- Speakers were randomly paired strangers on assigned topics (40).
- Each speaker took part in up to 4 conversations.
- Each dyad has exactly one conversation.

**Measure.** Transition floor offset (TFO): the gap or overlap at turn shifts, found by per-channel VAD and Heldner & Edlund 2010. Each TFO is attributed to the next speaker and averaged per speaker per conversation, giving 21,900 rows. The mean is 0.300 s, SD 0.228.

**Model.**
- lme4, fitted by REML.
- Fixed effects: age, sex, topic.
- Random intercepts: speaker and dyad.

**Result** (change in conditional R² when a term is dropped):
- dyad 0.415;
- speaker 0.128;
- topic, age and sex each about 0.01.

**The authors' claim:** a "dyadosyncratic" component stronger than the idiosyncratic one: "speakers in a specific dyad are much more similar to each other … than they are to themselves in a different dyad". They did not test familiar partners, and report no ICC and no convergence analysis.

**Reader's caveats.** These matter for comparison with M3.
1. **"Dyad" here is the conversation.** Each dyad has one conversation, and the two rows of a dyad are the two speakers' means in it. So the dyad term is everything the two speakers share in that call. That includes:
   - the topic-by-pair interaction;
   - mutual entrainment within the call;
   - the **telephone channel**. Line or codec delay and the VAD's behaviour on a given call add to both speakers' TFO alike.

   That is not a relationship effect in the SRM sense: directed, and stable across occasions.
2. **Two observations per dyad level**, both from one occasion. The undirected dyad variance is identified only as the covariance of the two speakers' means within a call. It cannot be separated from a call-level artifact.
3. **Strangers, telephone, no faces.**

### Templeton, Chang, Reynolds, Cone LeBeaumont & Wheatley 2022, "Fast response times signal social connection in conversation" (PNAS 119(4) e2116915119; PMC8794835)

Read in part: the verbatim text was cut at about 40 k of 75 k characters, and the rest came from the fetch tool's summary, marked as such.

**Design: an SRM-capable round-robin.**
- 66 undergraduates in six same-gender groups of 11. Each had a 10-min conversation with every other group member: 322 conversations, mostly strangers.
- Study 2: 22 of them with 3 close friends each.
- Response time comes from timestamped transcripts.

**Analysis.** Mixed-effects regressions of connection ratings on one's own and the partner's response time. **No actor/partner/relationship decomposition of response time is reported** in the part read.

**Findings:**
- Faster partner responses predict feeling connected, across conversations and within a conversation. Within a conversation, the partner term is b = −0.03, and one's own response time is not significant.
- Faster responders evoke more connection across partners.
- A listening experiment that manipulated the gaps shows the effect is causal for perceived connection.

## What follows for the search

1. **Partner-dependent reply timing is not new as a phenomenon.**
   - Cavalcanti & Skantze show a large shared pair-conversation component in TFO.
   - The entrainment literature shows convergence of latency within a call (Levitan et al. 2015; Heldner et al. 2009; found in search, not read).

   So under reading B, a mechanism whose capability is "per-partner reply timing" has prior work. It could be new only by measured gain against those methods, on the agent's problem.
2. **What M3's L adds.** Neither study separates a **directed, cross-occasion relationship effect** in reply timing from:
   - the call-level artifact;
   - within-call entrainment.

   M3's L and UB_L compare the **same pair across different interactions** of a session, with different prompts:
   - this removes call-specific topic and entrainment transients;
   - it keeps session-level instrument effects;
   - in improvised sessions, with many partners, the SRM can separate actor, partner and directed relationship.

   That is the gap. The L readout is not redundant (Q15).
3. **For the expected positive.** Fisher's 0.415 "dyad" share and Templeton's round-robin together suggest a positive UB_L. That is likely even if the directed relationship term is small, because session-level sharing (setup, entrainment carried across interactions) is large.
   - The amendment's "positive = not separable, possibly instrument" reading is therefore the right default.
   - Only the improvised SRM can say whether anything directed remains.
4. **A caution for the design side, from Templeton.** Reply speed is what makes a partner feel connected. An agent that *learned* per-partner timing to raise connection would be optimising the user's engagement. Nothing may reward that (brief; K4b).
   - Per-partner timing in B_T may only be **conditioned** on his words and times. That means matching his tempo as a population prior or a reflex.
   - It may never be scored by his felt connection or by his replies.
   - This is constraints.md L25 applied to timing.

## Sources

- https://arxiv.org/abs/2505.24736 and https://arxiv.org/html/2505.24736v1 (read)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8794835 (read in part)
- Levitan et al. 2015 (https://www.cs.columbia.edu/speech/PaperFiles/2015/entrainment_turn_2015.pdf) and Heldner et al. 2009 (https://www.cs.columbia.edu/speech/PaperFiles/2009/heldneretal09.pdf): found in search, **not read**
