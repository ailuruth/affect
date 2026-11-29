# Neural Cellular Automata Can Respond to Signals (Stovold 2023)

Citation: J. Stovold. "Neural Cellular Automata Can Respond to Signals." *ALIFE 2023*; arXiv 2305.12971v2 (January 2024).

## What was read
The arXiv PDF, extracted with pdftotext and read in full: abstract, introduction, NCA background, methods, results, and the visible part of the discussion. The figures are images of grown organisms, so I saw only their captions. The paper reports no quantitative metrics, only qualitative outcomes. I read it to find work newer than the repo's Mordvintsev 2020 note, in which a learned neural field takes *external input* rather than only growing from a seed.

## The object
- **Architecture.** The standard NCA (Mordvintsev et al. 2020).
  - Each cell of a 2-D grid carries a 16-dimensional state: RGB, an alpha "alive" channel, and 12 hidden channels.
  - Each step, every cell applies the same learned update, based on its 3×3 neighbourhood.
- **Internal ("genomic") signal.** Extra channels in the *seed cell only* encode a binary genome. The NCA must carry it through growth. Only the seed holds it; it is not supplied to every cell.
- **External signal.** A 17th, *read-only* "environment" channel. It is set to 1 for **one cell for one time step** after the organism is grown. The network reads it but cannot write it.
- **Training for external signals.** The "regenerating" pool regime is repurposed: the signal is applied in the same step as damage, and the target image switches when the signal arrives. The number of signals applied is tracked, so that the organism learns to switch *back and forth*. An earlier attempt changed once but then "had lost the ability to respond to signals".

## Results (qualitative)
- **Shape and size from one bit.** One genome bit selects between two emoji forms, or between a small and a large heart. A seed value of 0.5 grows a heart of *intermediate size* that was never shown in training. For orientation (0° against 180°, also tried at 90° and 270°), 0.5 does *not* give an intermediate.
- **Colour combinations do not generalise.** With several colour genes set at once, the network "is unable to generalise to other colours", and organisms become less stable.
- **External signal.** A one-cell, one-step signal reliably makes the *whole grown organism* change colour, and it can switch back and forth repeatedly.

## What it offers the engine
- **How emotion could form in it.** A learned local field can turn a *point, transient* input into a *global, persistent* change of state across the whole sheet, and can return to baseline on a later signal. That is the minimal "episode" behaviour (a local trigger, a global pattern, persistence, reversibility), learned from data with a single shared local rule. The parameter count does not depend on sheet size.
- **Learning from little data.** Training is cheap: one target image per state. But the targets were supplied. In the engine nothing supplies a target pattern for "the agent's state", so this training scheme does not transfer directly.

## What it cannot do
- **Composition fails.** Combining genes did not produce combined phenotypes. Interpolation worked for size but not for rotation. This is a direct negative for the hope that a field composes states for free. Composition here had to be learned, and was not.
- **The learning is supervised.** Every behaviour is trained against a target image. There is no self-organised pattern, no body to regulate, and no reading of others.
- There are no numbers: no stability rates, no success rates.

## Relation to existing repo notes
- [mordvintsev-2020-neural-cellular-automata.md](../../mordvintsev-2020-neural-cellular-automata.md): this paper extends that model with input channels. The persistence ("persistent" and "regenerating" regimes) is the property the engine would want from a body field.
- [kennedy-2020-stimulus-specific-persistent-state.md](../../kennedy-2020-stimulus-specific-persistent-state.md), [lottem-2018-serotonin-active-persistence.md](../../lottem-2018-serotonin-active-persistence.md): biological persistent states triggered by brief inputs. The NCA reaches the same input–persistence relation by a learned local rule on a sheet.
- [keller-welling-2021-topographic-vae.md](keller-welling-2021-topographic-vae.md): there, a topographic prior *did* produce some generalisation to combinations. Here a local dynamic rule did not. On this one point, the two pieces of evidence pull in opposite directions.
