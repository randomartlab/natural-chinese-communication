# English AI-writing patterns

Based on blader/humanizer (MIT) and Wikipedia "Signs of AI writing" (WikiProject AI Cleanup), plus patterns flagged by AI-writing detectors in real manuscript revisions. Treat these as signals that matter in clusters, not as proof.

## Vocabulary

Overused: delve, leverage, robust, seamless, pivotal, crucial, landscape, realm, tapestry, synergy, foster, underscore, showcase, navigate (figurative), intricate, multifaceted, holistic, nuanced, testament to, plays a vital role.
Sentence-initial adverbs: Crucially, Notably, Tellingly, Importantly, Furthermore, Moreover, Additionally.
Fix: use the plain word (use, strong, key, area, show), or say the concrete thing. Drop the adverb and let the sentence order carry the logic.

Undefined engineering slang in humanities or social-science papers (guardrail, breakage, desync, jitter): define it on first use or use a plain description.

## Structure

- Negative parallelism: "It's not X, it's Y." / "Not only X but also Y." Say Y.
- Rule of three: "fast, reliable, and scalable" when only one is supported.
- Staged reveals and hypophora: "The result? A 40% drop." Write "Latency fell 40%."
- Em-dash chains. Use full stops, commas, or parentheses.
- Uniform sentence length: long runs of 25–40 word sentences with the same rhythm. Mix in shorter sentences.
- Participial tails: "..., thereby enabling X" / "..., highlighting the importance of X." Delete or state the claim as its own sentence.
- Bold-label bullets ("**Speed:** ...") replacing paragraphs.
- Signposting: "In this section, we will explore..." Start the content.
- Summary endings: "In conclusion, ..." / "Overall, this highlights..." End on the last real point.
- Copula avoidance: "serves as", "stands as", "acts as". Use "is".

## Formatting

- Backticks only for real code, API names, or interface labels. Do not wrap quotes, numbers, or ordinary phrases in backticks.
- Quoted source text in italics or quotation marks, following the journal style.

## Stance

- Stacked hedges: "may potentially suggest". Use one hedge, matched to evidence.
- Sycophancy: "Great question!", "You're absolutely right."
- Vague attribution: "Experts argue...", "Studies show..." Name the source.
- Inflated significance: "a pivotal moment", "reshaping the field".

## Academic English specifically

- Keep necessary hedges (may, suggest, appear to) where evidence is indirect. Hyland (1998) shows hedging is a normal, expected part of research writing.
- State results with direct evidence plainly: "Players reset the conversation in 31 of 42 reviews."
- Prefer the specific verb: "we coded", "we excluded", over "we conducted an analysis of".
- Avoid scope inflation in translation: "no player complained about repetition" should not become "zero boredom".
- Keep defined terms identical across the paper. Do not swap a defined unit of analysis for a synonym.

## Detectors

AI detectors are unreliable and biased against non-native writers (Liang et al., 2023, Patterns 4(7):100779). The same unchanged paragraph can receive very different scores across runs. Do not rewrite text sentence by sentence to chase a detector score, and do not batch-paraphrase a whole manuscript. Revise for meaning and readability; keep the author's own wording where it is accurate.
