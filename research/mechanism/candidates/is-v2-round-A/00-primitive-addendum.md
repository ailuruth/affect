ADDENDUM FOR NEW-PRIMITIVE DESIGNERS (P1–P8). Apply on top of the designer brief.

Attention did not come from neuroscience or emotion research. It came from aligning words in translation, and became a general operation: score by a query, then mix by the scores. You do the same from your assigned field. Do NOT start from emotion, the brain, or existing agent architectures.

1. **Start from your field.** Pick what in it gives a genuinely useful operation, not what sounds deep. The field is a starting point, not decoration.
2. **State the new differentiable operation on its own, as one would state attention:**
   - its inputs and outputs (shapes);
   - the equation(s);
   - its cost (time and memory, as a function of sizes);
   - what it can compute that attention or a recurrent update cannot, with a concrete example;
   - how it is trained (gradients; any special estimator);
   - its failure modes.

   Put this first, as §0 "The operation", before any mention of emotion.
3. **Only then build the core mechanism** of the internal state around that operation. Show how the following come out of a state built on it:
   - emotion (as regions or trajectories, not labels);
   - reading the partner through the agent's own body;
   - learning by living;
   - needs, including the satiable bond need, as structure, with the carried constraints.
4. Everything else in the designer brief applies:
   - the 10 required items, a GPU training spec, and an M1 inference estimate;
   - what it cannot express;
   - novelty against prior work, including **whether the operation is genuinely new or an existing one renamed**. Check: attention, convolution, SSM scans, message passing, optimal transport, normalising flows, neural ODEs, Hopfield updates, mixture of experts.

ADDENDUM 2 (operator decision 2026-12-01, sixth; binding): aim for the BOLDEST operation and mechanism you can still state in equations. Do not judge your own novelty or check whether your operation is "really new"; the critics and the operator judge that. State the operation, what it computes, and how it trains. A strange, partly specified or expensive design is welcome; mark the open parts plainly and go on.
