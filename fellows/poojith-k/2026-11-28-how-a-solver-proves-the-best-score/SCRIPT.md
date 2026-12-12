# How a solver proves the best possible score

Final source narration. Timing follows measured approved audio. The numerical example is illustrative.

## B00HOOK - The best possible score

Hi, I am Poojith and this video is about how a solver can prove the best possible score in a flow network. This video uses AI-generated narration. Finding a good answer is useful. Knowing that no better answer is possible takes a different kind of evidence.

## B01NETWORK - Start with the rules

Here is an illustrative network. Flow travels from the source, on the left, to the sink, on the right. Each arrow has a capacity: the most it can carry. At either middle node, whatever comes in must go out. Those limits and that conservation rule define the problem we are solving.

## B02FLOW - A feasible answer

Send three units along the upper route and two along the lower route. Every arrow stays within its capacity, and the middle nodes balance. Five units reach the sink. That gives us a feasible answer, so the maximum is at least five. But a feasible answer alone does not prove that five is best.

## B03CUT - A limit no route can escape

Now put the sink on one side of a boundary and all the other nodes on the other. Any source-to-sink route must cross this cut. The forward arrows crossing it have capacities three and two. Together they can carry only five units. Whatever routing we try, this cut puts an upper bound of five on the flow. A different boundary, next to the source, would cross eight plus seven. Its capacity is fifteen. That is a valid upper bound too, but the smaller bound of five is the one that matters.

## B04PROOF - The bounds meet

We have a flow that achieves five, and a cut that allows at most five. The lower and upper bounds meet, so five is optimal. This is the max-flow, min-cut theorem. Ford and Fulkerson, and Elias, Feinstein and Shannon, published proofs in nineteen fifty-six. The cut is a checkable certificate, not just a confident answer. If the two values did not match, these particular certificates would leave a gap. We would still need a better flow, a tighter cut, or both.

## B05SOLVER - Check the returned evidence

In NetworkX, maximum flow returns both the flow value and the amounts assigned to the edges. A minimum-cut calculation returns a cut value and a partition of the nodes. For this example, both values are five. Check the edge capacities, check conservation, and add the forward crossing capacities. A directed cut does not count arrows pointing back across the boundary. The software output is useful evidence because these checks can be repeated independently, instead of trusting a success label.

## B06TAKEAWAY - A proof for the model

The proof is only as relevant as the network model. If a real constraint was left out, an optimal network flow may still be an unusable plan. The takeaway is simple: a feasible flow shows what can be achieved, and an equal-capacity cut proves that nothing better is possible in that network. Thanks for watching.

After the last line, hold the picture quietly before a three-second silent credit.
