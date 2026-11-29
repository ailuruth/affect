# The relationship between emotion models and artificial intelligence (Bartneck, Lyons & Saerbeck 2008)

Citation: C. Bartneck, M. Lyons, M. Saerbeck. "The relationship between emotion models and artificial intelligence." Proceedings of the SAB 2008 Workshop on the Role of Emotion in Adaptive Behavior and Cognitive Robotics, Osaka. Posted as arXiv:1706.09554 (2017).

What I read: the arXiv PDF, the abstract and the sections on the OCC model's four phases (categorization, quantification, interaction, mapping), in full. The remaining sections on general limits of emotion models were not read closely. This is a secondary source on OCC, by users of the model, not by its authors; it is used here only because the OCC book and the formalisations could not be fetched (see clore-ortony-2013-occ-psychological-construction.md).

## What it says about the fortunes-of-others branch
- **Worked example.** A character that likes bananas is given a bunch by the user. It evaluates the event's consequences *for the user* (pity, "since the user has a whole bunch of bananas less"), for itself (satisfaction), the user's action (admiration) and the object (love).
- **The relationship selects the emotion.** "First, it needs to know its relationship to the user, which was assumed to be good. Hence, pity is triggered and not resentment. Moreover, it needs to know what this event means to the user. Otherwise the character's happy-for category might be triggered (User Model)." So, in this reading, two inputs decide the fortunes-of-others emotion: what the event means for the other (needs a model of the other) and the relationship to the other.
- **Caveat on the example.** On the usual statement of OCC's 2×2 (desirable or undesirable for the other × liked or disliked other: happy-for, pity, resentment, gloating), an event bad for a disliked other should give gloating, and resentment should need an event *good* for a disliked other. I have not read that 2×2 in a primary source this session, so I flag the example as possibly loose rather than correct it.
- **Without a model of the other, the branch goes.** "If the character does not have a user model then it will by definition not be able to evaluate the consequences of an event for the user. In this case, the 'fortunes of others' emotional categories would need to be excluded." Ortony's own simplified set of ten categories, as reported here, drops every category that needs a user model.
- **Intensity.** For events, intensity is "desirability", which depends on the character's goal hierarchy; for actions praiseworthiness, for objects appealingness.

## What it offers for a relational affective state
- **What the state is.** The fortunes-of-others emotions need exactly two ingredients beyond the agent's own appraisal: an estimate of what the event means *for him* and a signed relation to him. Written as a map, the agent's reaction to his outcome is (relation sign) × (his outcome's value to him). This is the simplest bilinear form; it is rank 1 and its sign is the relation.
- **Without labels.** In the relational design the four OCC cells would be the four sign quadrants of one product, not four variables. The paper is evidence that practitioners found the four-category version brittle and data-hungry ("an exhaustive table"); a learned bilinear map replaces the table with one signed factor per relation and a learned reading of his outcome.
- **Reading him through its own body.** Not addressed; the "user model" is symbolic.
- **Order effects.** Not addressed.

## Limits
Secondary, informal, one example with a probable slip; no data. It is evidence about how OCC has been implemented, not about how people work.

## Relation to existing repo notes
- **houlihan-2023-emotion-prediction-generative-tom.md**: replaces the hand-built "user model" with inverse planning over the other's utility, and shows (SocialLesion, ccc .663 vs .854) that the other's payoff must enter the observer's appraisal.
- **zaki-2014-motivated-empathy.md**: its appraisal form (d), the other's state evaluated relative to the observer's outcome, is the same sign-by-relation idea in verbal form.

## Verdict
reject as evidence; keep as the clearest open statement that OCC's emotions about others need (a) the event's value to him and (b) a signed relation, and nothing else.
