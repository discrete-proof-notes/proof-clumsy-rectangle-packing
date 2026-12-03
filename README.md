# Six is the clumsy free packing number of the 3 by 6 rectangle

[Original question / 原题](https://arxiv.org/pdf/2203.06675#page=21)

Miller, O'Connor and Shank state in Question 4.1 that they expect the free packing number for the 3 by 6 rectangle on its 18 by 18 board to equal eight. The exact value is six. This resolves the specific equality proposed there. The general problem for arbitrary rectangles remains open. [Original paper, §4.1](https://arxiv.org/pdf/2203.06675#page=21)

Use zero-based integer coordinates and describe each tile by (left, bottom, width, height). A six-tile maximal packing is

    (2,5,6,3)   (5,2,6,3)   (13,2,3,6)
    (2,13,6,3)  (5,10,6,3)  (13,10,3,6).

The upper bound can be checked by taking the 108 occupied unit squares. They are distinct and meet each of the 416 possible rectangles, including both orientations. There are 16·13 translations per orientation.

For the lower bound, give every placement p a mask N(p) of the placements having at least one square in common with it, including itself. A partial search state records all undominated placements U, all placements A still available for selection, and a remaining budget b. If U is empty the partial packing is maximal. Otherwise choose a target u in U with the fewest possibilities in N(u)∩A. A maximal extension must select at least one of them. For each choice p recurse on U minus N(p), A minus N(p), with budget b−1. After each unsuccessful branch, remove p from A for the remaining siblings: any solution containing p and a later sibling was already covered by the p branch.

A target with no choice makes the branch impossible. Further, any collection of targets whose available-choice masks are pairwise disjoint requires that many additional placements. The program builds one such collection greedily and prunes when its size exceeds b. These tests can only eliminate impossible branches. The remaining budget decreases on every recursive call. Starting with all 416 placements available and a budget of five yields no solution. The companion Python program also checks the upper bound with sets of individual squares, separately from the interval intersection code for the lower bound. AI-assisted proof and certificate for independent review.


## Reproduce

- `python batch4-rectangle-packing-check.py`
