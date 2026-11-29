# Tigges, Hollinsworth, Geiger & Nanda 2023: one causal sentiment direction in pretrained transformers, and a "summarisation motif" that stores it on punctuation and names

Tigges, C., Hollinsworth, O. J., Geiger, A. & Nanda, N. (2023). "Linear Representations of Sentiment in Large Language Models." arXiv:2310.15154v1 (23 Oct 2023), pre-publication draft.

**What I read (2026-11-29):** the arXiv v1 PDF, text-extracted, read in full for the main text (§§1–6: datasets and models, five direction-finding methods, causal interventions, correlational and causal evaluation, circuit analyses, summarisation motif, SST validation, limitations, implications) and the reference list. The appendix (A.1–A.8: clustering, activation addition, negation, detailed circuits, extra summarisation results, neuron analysis, metrics, toy datasets) was **only skimmed by section heading and neuron examples**.

## Exact setup
- **Models:** GPT-2 small (85M) and Pythia 160M, 410M, 1.4B, 2.8B. All are pretrained next-token predictors, and the paper does no training. Their pretraining corpora are not described in this paper beyond "OpenWebText … is the pretraining dataset for GPT-2".
- **Finding a direction:** from a templated "ToyMovieReview" set ("I thought this movie was ADJ, I VERBed it. Conclusion: This movie is"), 85 adjectives split 55/30, with residual-stream activations at the adjective. There are five methods: mean difference, **2-means clustering (unsupervised)**, logistic regression, PCA, and distributed alignment search (DAS, trained on logit difference). Pairwise cosines between methods are 0.73–0.99 in GPT-2's first layer; cosine with a random direction is ≤ 0.024.
- **Causal tests:** directional activation patching (swap only the component along the direction between a prompt and its sentiment-flipped twin), directional ablation, and activation addition.

## What emerged, with numbers
- **One bipolar axis.** Binning OpenWebText tokens by projection onto the K-means direction (layer 1 of GPT-2) and having GPT-4 label them gives negative tails, positive tails, and a large neutral middle (the authors read the middle as superposition). Classifying the extreme 0.1 % tokens is 78–89 % accurate across methods. The direction was fitted on **30 positive and 30 negative adjectives**, and it reads sentiment on French Harry Potter text and on medical and political text.
- **Negation flips it during the forward pass:** on 27 negation examples, 78–100 % of activations flip sign between layers 1 and 10 (e.g. "doubt", "fail" in "Don't doubt it").
- **Causal.** Directional patching in Pythia-1.4b: DAS flips 100 % of toy prompts and 53.5 % of SST prompts. Unsupervised K-means flips 72.7 % (toy) and 14.8 % (SST). Random directions flip about 0 %. Generalisation to SST is best at **middle layers**.
- **Necessity on real data:** ablating the DAS direction at every token and layer on SST (Pythia-2.8b, examples it gets right) cuts the logit difference by 71 % and accuracy to 62 %. Ablating random directions changes < 1 %. In the abstract's accounting, **76 % of above-chance accuracy is lost**.
- **Summarisation motif.** Sentiment is aggregated onto tokens with no valence of their own (commas, periods, the final "movie", a repeated name) and read from there. In GPT-2's toy circuit, heads 7.1 and 7.5 write it to the SUM position. Ablating the direction **only at commas** costs 18 % of the logit difference and 18 % of accuracy, "nearly 50 %" of the direction-mediated ability. With 0, 10, 18 and 22 irrelevant tokens inserted, the period-to-phrase importance ratio rises 0.29 → 0.63 → 0.92 → 1.15, so the summary point matters more as distance grows.

## What it implies for an engine where emotion must emerge
- **Objective plus scale suffices for a valence axis.** Next-token prediction on web text yields a linear, bipolar, causal valence coordinate in models as small as 85M parameters. It is low-rank, found by 2-means on 60 words, and steerable.
- **But it is not a persistent state.** In a transformer the valence of a stretch is *written to a few positions* (punctuation, names) and *read back by attention*. The analogue of mood is a cached summary in the context, not a variable that evolves. This matches the Anthropic finding that emotion vectors are locally scoped. Persistence across a conversation would come from rereading summaries, not from carrying them.
- **The summary-token motif is relevant to "emotion as compressed summary".** The model learns, unprompted, to compress the evaluative gist of a clause into a bottleneck position, and later computation depends on the bottleneck more than on the source words as distance grows. That is an emergent compression of value for downstream use. Its content, though, is the *text's* sentiment, not the model's.
- **Scale:** the pretraining is huge (not quantified in the paper), but **finding** and **using** the direction needed 60 words.

## Limits
- Templated toy prompts for fitting; GPT-4 as the labeller of tokens with a "cursory" human check; DAS can overfit and push activations off distribution (the authors warn of this); the direction may split into finer features; analysis focused on attention heads, with MLPs largely left out.

## Relation to repo notes
- research/anthropic-emotion-concepts.md: the same picture at much larger scale (valence is PC1, 26 % of variance; locally scoped; no persistent state). Tigges gives the mechanism of that local scoping, which is summarisation at punctuation plus attention.
- radford-2017-sentiment-neuron.md (this folder): a recurrent model carries the same variable as one unit of state, while the transformer caches it at positions.
- research/zou-2023-representation-engineering.md and research/turner-2023-activation-addition.md: the steering methods used here.
- research/williams-functional-valence.md: whether such directions count as functional valence of the *model* rather than of the text is exactly that note's question. On Tigges's evidence the direction encodes the text's sentiment.
