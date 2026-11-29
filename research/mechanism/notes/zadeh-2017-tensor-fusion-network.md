# Tensor Fusion Network for multimodal sentiment analysis (Zadeh, Chen, Poria, Cambria & Morency 2017)

Citation: A. Zadeh, M. Chen, S. Poria, E. Cambria, L.-P. Morency. "Tensor Fusion Network for multimodal sentiment analysis." *EMNLP* 2017. arXiv:1707.07250.

What I read: the arXiv PDF in full, including Tables 1-5 and the footnote on parameter-matched early fusion. Chosen for the optional item 5 because it is the cleanest published comparison of an outer-product state against concatenation followed by an MLP, in an affect task. It is not dyadic and it is a label-trained classifier, which the project forbids; it is read only for the structural comparison.

## The object
- Three modality embeddings from separate subnetworks: language z^l ∈ R^128 (LSTM), visual z^v ∈ R^32 and acoustic z^a ∈ R^32.
- **Tensor fusion:** z^m = [z^l; 1] ⊗ [z^v; 1] ⊗ [z^a; 1] ∈ R^{129×33×33}. The appended 1 makes the cube contain the unimodal vectors, the three bimodal outer products and the trimodal product as subregions. No learnable parameters in the fusion itself. "Early fusion ... can be seen as a special case of Tensor Fusion with only unimodal interactions."
- Then a two-layer, 128-unit ReLU MLP to the output (binary, 5-class, or regression on [−3, 3]).
- Motivating examples are interactions with sign change: "This movie is sick" is positive with a smile and negative with a frown.

## Results (CMU-MOSI: 2,199 opinion utterances, 93 speakers, 5-fold speaker-independent cross-validation)
- TFN: binary 77.1% accuracy (F1 77.9), 5-class 42.0%, regression MAE 0.87, r = 0.70. Previous best (C-MKL) 73.1% binary; human 85.7%.
- **Against concatenation (TFN_early, same embeddings concatenated into the same MLP):** 75.2% binary (F1 76.2), 5-class 39.0%, MAE 0.96, r = 0.63. Footnote: early-fusion variants with parameters and units increased to match TFN "performed similarly to TFN_early (and lower than our TFN model)", numbers not reported.
- Subtensor ablations: bimodal only 75.2 / 39.6 / 0.92 / 0.65; trimodal only 74.5 / 38.9 / 0.93 / 0.65; no trimodal 75.3 / 39.7 / 0.919 / 0.66; full TFN best on all four. Language alone 74.8 / 38.5 / 0.99 / 0.61.
- The authors' explanation for low overfitting despite ~140k fusion dimensions: the outer-product coordinates "are easy to interpret and semantically very meaningful (i.e., the manifold that they lie on is not complex but just high dimensional)".

## What it offers for a relational affective state
- **What is gained over concatenation + MLP, with numbers.** On a small data set (2,199 items), giving the MLP the explicit products instead of the concatenation raised 5-class accuracy by 3 points and correlation from 0.63 to 0.70, and a parameter-matched concatenation did not close the gap (by the authors' unreported check). This is the empirical shape of the claim the design needs: an MLP can in principle learn products from a concatenation, but with little data it does not, and providing the product structure is a sample-efficiency gain, not an expressivity gain.
- **The [x; 1] ⊗ [y; 1] trick.** For the engine, [v_self; 1] ⊗ [v_his; 1] holds my state, his reading and the full relational product in one object, so a downstream read-out can use the separable parts and the "about him" part without a separate route. The bilinear block is the place where the sign of my reaction to his state lives.
- **Emotion about him without labels.** Not addressed; TFN is trained on sentiment labels.
- **Order effects, reading through one's own body.** Not addressed; fusion is static and per utterance.

## Limits
- Not dyadic: the product is between modalities of one speaker, not between self and other.
- Label-trained classifier (forbidden for the engine's state).
- Single data set, single split scheme; the parameter-matched comparison is asserted without numbers; differences of 2 to 3 points with 5-fold CV and no reported variance.
- Size grows multiplicatively (129 × 33 × 33); later work (not read here) uses low-rank factorisations for this reason.
- **Flat-to-copy.** An outer product contains the identity-like diagonal (self_i × his_i) among its coordinates; a read-out that learns "my next state = the diagonal of the product" is the copy route with a gain. The structure does not forbid it.

## Relation to existing repo notes
- **social-appraisal-synthesis.md**: "same input, opposite outputs" (van Kleef 2004a) and per-expression sign flips are interaction effects; TFN's motivating example (same words, smile vs frown) is the within-speaker version. The product representation is what makes such sign flips cheap to learn.
- **houlihan-2023-emotion-prediction-generative-tom.md**: a sparse linear map from appraisals to emotions; TFN shows the same read-out is easier when the inputs already contain the products.

## Verdict
watch (structural evidence only). The one published number here on outer product versus concatenation + MLP in an affect task: a modest, sample-efficiency-type gain, not shown to survive larger data.
