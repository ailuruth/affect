# FA1: a state of what is under way

Designer FA1, round FA, 2026-12-22. New field: motor synergies and movement primitives. Rewritten under the operator decision of 2026-12-22 (design only).

**Changed since the first version.** There, everything under way was over within a minute of an absence, and only its manner crossed the gap. Now each pattern also stores, when it begins, *what will carry it forward*: time alone, or what the two people do. So something can stay unfinished across an absence. That is the main idea of this version.

## 1. The operation

r is the person: ∘ is her, • is her running model of him, r̄ is the other of the two. Each person has the same few movement patterns. Each pattern has a **progress** q, from 0 (just begun) to 1 (finished), and **settings** u, the way it was begun. Together they are the state s = [q; u]. Lines (1) and (2) act on each pattern separately.

$$
\textbf{(1) start}\qquad g^r_t=m^r_t\big(1-e^{-[a^r_t]_+}\big),\qquad \big(a^r_t,\ b^r_t,\ w^r_t\big)=\mathrm{MLP}\big[\xi^r_t;\ \xi^{\bar r}_t;\ s^r_{t-1};\ s^{\bar r}_{t-1}\big]
$$

$$
\textbf{(2) run}\qquad u^r_t=(1-g^r_t)\,u^r_{t-1}+g^r_t\tanh w^r_t,\qquad q^r_t=\min\!\Big(1,\ (1-g^r_t)\,q^r_{t-1}+\Delta t\,\varrho_1\Big[e^{-c(1-u^r_{t,1})}+m^r_t\,\sigma(b^r_t)\,e^{-c(1-u^r_{t,2})}\Big]\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\mathrm{MLP}_\tau\big[\,o^{\circ}_t;\ o^{\bullet}_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\big],\qquad o^r_t=\big[\cos(\pi j\,q^r_t)\big]_{j=0}^{3}\otimes\big[1;\ u^r_t\big]
$$

**Honest count:** three equations. Line (2) updates the two parts of one state, so it holds two assignments.

**In words.**
- **Start.** What both people are doing, together with what is already under way in both, can begin a pattern again. One gate g puts its progress back and writes its settings.
- **Run.** Progress then grows at two speeds, both written at the start. The first (u₁) runs on time alone. The second (u₂) counts only while that person is there (m = 1), and only as far as the moment moves it on (σ(b)). At 1 the run stops.
- **Read.** Progress becomes a learned time course, scaled by the settings. That is the field's own form: a waveform with an amplitude and an onset.

When nobody is there, m = 0. Nothing begins, the second speed counts nothing, and only the first goes on.

## 2. What is learned

- **Inputs.** Per 100-ms window and person, 65 cleaned features of face, head and voice, with 65 validity marks. ξ is a 32-number summary of a person's last 0.8 s, made by one causal convolution shared by both people. It is zero for someone who is absent. m says whether that person is there. Δt is the time since the last step: 0.1 s in a meeting, the whole length for an absence.
- **State.** Four patterns per person, each with one progress in [0, 1] and four settings in [−1, 1]: 20 numbers per person, 40 in all. Two settings are the speeds; two have no assigned role.
- **Parameters.** The start law is an MLP from 104 numbers through 128 to 24 (per pattern a start, a drive and four settings): about 16,500 weights, **the same for both people**. The encoder has roughly 50,000 to 140,000 weights, the read a similar order. The settings at birth are 16 learned numbers; at birth nothing is under way (q = 1).
- **Outputs.** A mean and a variance for each person's features at a horizon τ.
- **Fixed by hand:** the number of patterns and settings, and the range of the speeds. With ϱ₁ = 2.5 per second and c = 8, a run can last from 0.4 seconds to about 41 days. Where in that range a run lies is learned and written at each start.
- **Learned:** which patterns exist, when they begin, what moves them on, how long they last, what they look like. None has a name.

## 3. What the state means across an absence

Nobody moves in an absence, so a state that summarised movement would have nothing to say about it. This one does, because it holds **what had not finished**.

After an absence of length D, for each pattern,

  **q(D) = min(1, q + D·ϱ₁e^{−c(1−u₁)}),  u(D) = u.**

*Proof.* m = 0 makes g = 0 and removes the second speed; u then does not change, so the first speed is constant. ∎ Cutting the absence into parts changes nothing: min(1, min(1, q + D₁ϱ) + D₂ϱ) = min(1, q + (D₁ + D₂)ϱ).

Write T = (1 − q)/ϱ for the time a pattern still needs, with ϱ its speed on time alone. Three things can have happened when he returns:

1. **It finished while they were apart** (D ≥ T). Only its settings remain: how it was done, no longer that it is going on.
2. **It ran on** (D < T). It is further along by D/span, so the absence is felt in the measure of the thing itself. The same day is nearly nothing for one pattern and most of its course for another.
3. **It waited** (first speed near zero, second not). It stands where it stood. Time does not finish it; only being together does.

**The length of forgetting is part of the content.** Take two pasts that differ only in how far one pattern had come. The difference is gone exactly when both runs have finished, and that time was written when they began. In a leaky memory the time constant belongs to the memory. Here it belongs to the thing remembered.

**A course can span meetings.** If the second speed carries a run and the first is negligible, q adds up what happened over several meetings, and the absences between them add nothing, however long they are.

**His row.** It is her model of him. In an absence she goes on carrying where *he* was: she can have him still in the middle of something, or finished with it. She gets no news of him, and the state invents none. Nothing begins in either row while nobody is there.

### Why this is a state of hers and not only a compression of motion

- **The remainder was never shown.** A compression keeps what the frames contained. 1 − q is the part of a course that no frame has contained yet. It is about what has not happened.
- **It changes what comes next.** Line (1) reads both rows. The same movement of his can begin one pattern in her if something was still under way, and another if it had finished. That is a readiness to act, in Frijda's sense (from memory), and it needs nobody to be moving.
- **She has one repertoire.** She follows him with the same patterns she moves with, under the same law (Principle 3).
- **It must be earned.** If training makes line (1) ignore the state and the other person, each row *is* only a compression of one person's motion, and this claim falls. The form allows a state of hers. It does not guarantee one.

A related human finding is that people tend to take up an interrupted task again (Ovsiankina 1928, from memory). I use it only as a sign that "unfinished" is a real kind of state. Nothing in the equations favours resuming, and whether an unfinished pattern draws her at all is left to training.

### What it does not hold

- **It keeps, but does not defend.** In an absence every setting stays where it is, a chance value as faithfully as a habit. EZ2 pulls a disturbed condition back; this does not.
- **One run per pattern.** A new start overwrites the old one, and what it was is lost.
- **A finished run does not say when it finished.**
- **A weak start gives a mixture.** At g = 0.3, progress goes back only part of the way. If training settles on many weak starts, "under way" is the wrong word, and the operation is a leaky average.
- **It is not a need or a wish.** Unfinished does not mean wanted.

**Two operator switches matter here, and neither is decided.** If `own.time` is set so that time apart only fades, D counts as zero for runs, and everything unfinished waits. If a permanence floor is set, settings and progress also drift to their birth values at that rate, so nothing waits for ever.

## 4. Training: data, objective, and whether it would lead there

**Data.** The Seamless Interaction train split, both people's features per 100 ms, several interactions of one pair joined into a longer life with artificial absences between them. Similar recordings of real interaction can be added.

**Objective.** The log-likelihood of both people's features over windows from 0.5 to 30 seconds ahead. I include horizons below 2 seconds because most movements are short. Nothing is asked of starts, progress or settings, and no term scores or rewards his expressions.

**What would lead training to progress.** The last 0.8 s reach the read directly, so the state helps only by what it knows beyond them. Progress helps where what follows depends on how long ago something began, or on how much has happened since. The stored speed helps where the way a thing began already tells how long it will take.

**What would lead it to waiting.** The artificial absences cannot teach it. The recordings on either side were not one interrupted event, so nothing unfinished in the first is really taken up in the second. **Stillness inside a recording can.** When both people fall still for some seconds, either what follows depends on the time that passed, or it goes on as if the pause had not been there. Forecasts of up to 30 s reward telling these apart, and that is the difference between the two speeds. An absence is then the limit in which the second speed is exactly zero. So waiting is learned from pauses and carried to absences **by the form**. That step from seconds to days is an extrapolation, and the data cannot confirm it.

**Do gradients reach it?**
- *Across an absence, yes, at any length.* The derivative with respect to earlier settings, holding progress fixed, is the identity. With respect to earlier progress it is 1 while the run is unfinished and 0 once it has finished. With respect to the first speed's setting it is c·Dϱ, and an unfinished run has Dϱ ≤ 1, so it is at most c = 8, for a second or a month.
- *Within a meeting* I have no bound: line (1) feeds the state back into itself through an MLP.
- *Finished runs pass nothing back through q.* If every run finishes early, progress stops learning.
- *The rectifier passes nothing back where no start is proposed.* A smooth stand-in for its slope is needed in training.

**What training would rather do.** Three simpler solutions are open: (a) a small constant gate, which is a leaky average; (b) one drive that is always on, which makes the two speeds one; (c) ignoring the other person. Nothing in the objective forbids any of them. I expect (a) or (b) first, and a result close to a plain gated cell. Each has a plain sign: progress adds nothing to the forecast, the second speed adds nothing, or the other person's row adds nothing. The matching claim would then be withdrawn.

## 5. How it differs

**First, the plain statement.** I cannot show that it represents anything a sufficiently large gated cell cannot approximate over meetings of bounded length. A single gate that resets a ramp and writes contents is close to a minimal gated unit (Zhou et al. 2016) with a clock attached. A linear memory can carry the same facts too: hold the finishing time in one coordinate, count time in a second, and let a nonlinear read compare them. **What is new is a form, not a power.** For every weight and every length of absence, a run ends completely after a finite time, that time is stored with it, and time and shared activity are kept apart.

- **Attention** recalls stored moments by content. This recalls none. Attention can work out how long ago something was, if the moment and its time are kept. It has no state that moves on by itself while nothing arrives.
- **State-space models (S4, Mamba)** forget at rates that belong to the channel, or that the present input selects. Mamba can also stop its clock during stillness. Within one layer it does so because of what the input is *now*, not because of how the thing in that channel was begun. Here one stillness stops one run and lets another go on, and the stored content decides. Stacked layers can imitate this. The price is that line (1) reads the state, so a sequence cannot be processed in parallel.
- **LSTM and GRU** are the closest relatives. They are freer and may win. Tallec and Ollivier (2018) show that learned gates already adapt to changes of tempo, so tempo alone is no argument for this design. A gated cell offers no guarantee about an absence longer than any it was trained on.
- **Memory networks (NTM, DNC)** write to and read from addressed slots. The patterns here are not addresses, and nothing is looked up.
- **Switching models with explicit durations** (for example Ansari et al. 2021) are the closest in idea: they count the time spent in a regime. They hold one regime at a time and learn how long each kind lasts. Here several patterns run at once in two people who affect each other, each run carries its own length, and a run can be moved on by activity instead of time.

**Nearest earlier designs.**
- **EZ2's reaction network** holds one condition among several and defends it, but a condition never ends by itself. This is the reverse: everything ends or waits, and nothing is defended. They complement each other. Whether one operation of three equations can do both, a condition that defends itself *until its course has run*, is the question I would pass on.
- **EI3** holds which relation joins the two people's movements at each lag. It does not say that something has begun and not finished.
- **ER2** forecasts who will be speaking. Here there is no turn and no voice class; a face that has started to change is as much under way as a sentence.
- **DI4 and DJ2** derived her gestures by hand, to drive her acts. Here no gesture is derived and no act is produced.

## 6. What comes from the field, and what does not

- **Waveform, amplitude, onset.** d'Avella, Saltiel and Bizzi (2003) describe muscle activity as a few time-varying synergies, each scaled and shifted in time.
- **A phase separate from the clock.** Movement primitives run on a phase of their own (Ijspeert et al. 2013). Paraschos et al. (2013) let it be any rising function of time from 0 at the beginning to 1 at the end, and change speed by its rate. Progress is that phase.
- **Few patterns in faces.** Chiovetto et al. (2018) found two primitives enough for 11 recorded expressions. This supports "few", not the number four, and not free conversation.
- **Speed set at the start.** In monkeys producing time intervals, frontal activity runs at a speed set by its input and initial condition (Remington et al. 2018).
- **Against the field.** Whether synergies are units of control or a by-product of task and body is disputed (Tresch and Jarc 2009). Nothing here depends on it.
- **Mine, not the field's:** the second speed, moved on by what happens and written at the start, and with it waiting across an absence. I did not search for earlier work with exactly this form.
- **Left out:** rhythms, which never end; goals and attractors, which would be derived; a penalty on starts, which would manufacture the patterns it is meant to find.

## 7. Verdict

**The idea is better than the evidence training could give it.** "What had not finished, and what would finish it" is a plain meaning for a state across an absence. It is exact in the equations, and I know of no earlier design here whose content is that. Against it: it adds no provable power, nothing in the objective rewards clear starts, and waiting over days would be an extrapolation from pauses of seconds. I would carry the idea forward, most of all as something to join with a state that defends what it holds, rather than train this operation alone first.

---

**Read for this version:** the restated brief; the end of problem-core-operation.md, with both decisions. **From before:** EZ1, EZ2, CCEZ1 and CCEZ3 in full; CCEZ2 and brief.md almost in full; report.md, EZ3, EZ4, EW2–EW5, EI3, ER2, DI4 and DJ2 in part. **Not read:** EZ5, EZ6, the other FA designs, most of the X-files' text, and any cited paper in full. The cited works were checked by web search through abstracts or extracts, except those marked "from memory". What is said of S4, Mamba, LSTM, GRU, NTM and DNC is also from memory. The first version had private scripts; nothing here rests on them.

No code, experiments or simulations were written or run for this version. No operator switch is decided, and no fixed text for Claude is proposed.
