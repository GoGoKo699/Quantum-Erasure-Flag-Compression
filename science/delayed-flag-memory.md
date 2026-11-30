# Exact flag memory before the syndrome

The [fixed 18-qubit CSS code](construction.md) for erasure-flag compression needs a four-dimensional flag for one exact use. Delaying the syndrome adds a separate resource cost. The decoder can receive this flag, retain a qutrit and one classical bit, and still correct every logical input, including a qubit entangled with a reference. One retained qubit is insufficient even with unlimited classical storage.

## Interface and result

Use $`m`$ independent replacement blocks with the supplied CSS encoder on each block and positive probability for every event string. A monitor learns the string and sends one flag on a noiseless system of minimum possible dimension $`4^m`$. The flag can be mixed or jointly encoded across blocks. The decoder processes the flag before any access to the corrupted data or its stabilizer syndrome. Across that cut it keeps a quantum register of dimension at most $`d`$ and a classical record. Ancillas and operations are unrestricted before and after the cut. The stated registers are the entire retained information from the flag. After the cut the decoder has the data and must implement the logical identity channel exactly. No preshared entanglement is available.

The minimum persistent dimension is $`3^m`$. At that dimension, the minimum classical alphabet size is $`\lceil(4/3)^m\rceil`$. In binary hardware the smallest persistent quantum width is $`\lceil m\log_2 3\rceil`$ qubits, and at dimension $`3^m`$ the classical width is $`\lceil m\log_2(4/3)\rceil`$ bits. The width counts storage across the cut. Implementing basis changes, packing, and the late decoder also uses gates and can require temporary workspace.

## Orthogonality after the early operation

Write $`S_v`$ for the support of the flag for event string $`v`$. A conflict edge means a cross product of the two events' error operators has a nonscalar compression to the code. For independent uses of the fixed code the conflict graph is the OR power of the one-block graph. A conflict at one coordinate has a witness with identities in every other coordinate, since every replacement Kraus span contains the identity. In a nonconflicting pair of strings all elementary tensor cross products have scalar compression to the code.

Represent the early operation by Kraus maps $`K_{b,j}`$ to the retained register, with observed classical outcome $`b`$ and unobserved Kraus index $`j`$. After this operation the orthogonal output sectors for distinct $`b`$ are already distinguishable. In the same sector $`b`$, the [exact flag criterion](model.md#exact-flag-theorem) from Knill–Laflamme requires

```math
\langle f|K_{b,j}^{\dagger}K_{b,\ell}|g\rangle=0
\quad\text{for every edge }vw,\ f\in S_v,\ g\in S_w,\text{ and all }j,\ell.
```

The post-instrument flag support in outcome $`b`$ is the span of all $`K_{b,j}S_v`$. Exact recovery forces orthogonality of those spans on every edge. The requirement is sufficient by the same criterion. It applies to exact recovery with arbitrary joint operations on the retained flag and corrupted data. For continuous records, use the trace of the finite-dimensional instrument's Choi measure as a dominating measure and choose a measurable Kraus density. The corrected logical evolution has a rank-one Choi operator. Its mass outside the identity line is the integral of nonnegative contributions from individual outcomes, and each contribution vanishes almost everywhere. The outcome probability is independent of the logical input, since the early instrument sees only the flag. For almost every outcome of positive weight, the normalized conditional decoder therefore realizes the logical identity and the same Kraus-product condition holds.

## One-block diagonal constraint

The [one-block graph](construction.md#code-and-conflict-graph) is the 13-vertex Yu–Oh graph plus a universal apex. The three axis labels and the apex form a clique. Their nonzero flag supports occupy four orthogonal lines and define a basis of every optimal four-dimensional flag space. All other flag supports are in the three-dimensional space orthogonal to the apex. Consider a Hermitian operator $`A`$ with zero matrix elements between flag supports on every edge. The clique forces $`A`$ to be diagonal in this basis.

Every edge of the 13-vertex graph has an endpoint corresponding to an axis or one of the six plane labels in the original ray list. Each plane label is adjacent to the missing axis, so its assigned support lies in the corresponding coordinate plane for any exact encoding. There are no edges between the four remaining labels. Thus an edge in the nonapex part has at most two possibly nonzero coordinate products, even after changing the flag encoding. For a pair of support vectors, the sum of these products and the sum weighted by the diagonal entries of $`A`$ both vanish. If the entries on those two coordinates differ, each product vanishes. If the entries agree, their sum vanishes within the shared eigenspace. In either case, projection onto each eigenspace of the nonapex restriction of $`A`$ preserves all the nonapex edge orthogonalities.

If the nonapex restriction were nonscalar, its eigenspaces would have dimension one or two. Choose a nonzero projected vector for each vertex and use a separate palette in each eigenspace. A one-dimensional space needs one color. In complex dimension two each ray has a unique perpendicular ray, so two colors suffice by assigning opposite colors to each perpendicular pair of rays. The total would be at most three colors. The [full graph has chromatic number five](rates.md), and its universal apex uses a separate color, so the 13-vertex graph needs four. Therefore $`A`$ acts as one scalar on the nonapex space and another on the apex line.

## Many blocks and joint flag encodings

Products of one-block clique labels form a clique of size $`4^m`$. Its flags have one-dimensional supports and give a basis of the entire transmitted flag space. Fix all but one coordinate to clique labels and vary the remaining event over all fourteen labels. Every off-slice basis vector conflicts in a fixed coordinate with each event in the slice. Thus the slice flags live in its four-dimensional coordinate subspace and realize the one-block graph there.

An operator $`A`$ obeying the edge constraints is diagonal by the full clique when $`A`$ is Hermitian. The one-block constraint in each slice makes the three nonapex diagonal entries equal whenever the other coordinates are fixed to clique labels. Vary one coordinate at a time to see that $`A`$ is scalar on each sector of basis words with the same apex positions. A sector with $`k`$ nonapex positions has dimension $`3^k`$, with $`\binom{m}{k}`$ such sectors. The conclusion also holds for every same-outcome cross product $`K_{b,j}^\dagger K_{b,\ell}`$. Its adjoint obeys the edge constraints because edge orthogonality holds in both directions, so both Hermitian operators $`(A+A^\dagger)/2`$ and $`(A-A^\dagger)/(2i)`$ obey them as well.

By completeness of the instrument, the all-nonapex sector must have a nonzero weight for some $`K_{b,j}`$. On that sector this map is a nonzero scaled isometry, forcing $`d\ge 3^m`$. If the record is continuous the integrated weight is one on this sector, so a strictly positive weight occurs on a set of positive measure.

## Constructive storage and classical cost

Each transmitted flag is supported wholly in the sector specified by the apex positions of its event string. A basis word with a different apex pattern conflicts at a mismatched coordinate. Consequently, projecting onto any grouping of sectors preserves the input flag within its group. Before the syndrome, measure the group, pack its full subspace isometrically into the retained register, and record the group label. After the syndrome, undo the packing or pull the usual syndrome-dependent measurement back through the isometry. Then apply the corresponding logical correction. For the published product flags the sector test can be implemented with nondestructive apex-versus-nonapex tests on the two-qubit flag packets. When using fewer classical symbols, a coherent computation of the group label followed by measurement reads only the group. Packing can use an agreed basis enumeration and reversible indexing.

At each classical outcome, call a sector active if any Kraus map has nonzero weight on it. Distinct active sectors have orthogonal output subspaces within the same outcome, even across unobserved Kraus indices, by the cross-product constraint. Each active sector contributes at least its full dimension. Assign each sector to any one outcome where it is active, which is possible by completeness. Each outcome then holds a group of sectors whose dimensions sum to at most $`d`$. The protocol above realizes every such grouping, so the minimum alphabet is the minimum number of bins of capacity $`d`$ to hold the sectors.

At $`d=3^m`$, sort sectors in decreasing size and fill each bin until the next sector would overflow. When a sector of size $`3^k`$ is considered, capacity and all previously packed sizes in that bin are multiples of $`3^k`$. Any bin closed at that step must therefore be full. The total dimension is $`4^m`$, giving exactly $`\lceil 4^m/3^m\rceil`$ groups. For example, three blocks transmit six qubits and can retain a dimension-27 register (five physical qubits) with a three-symbol classical record (two fixed-length bits).

More generally, for any integer $`d\ge 3^m`$, the exact minimum alphabet is

```math
M(d)=\max_{0\le k\le m}\left\lceil
\frac{\sum_{j=k}^m \binom mj 3^{j-k}}{\lfloor d/3^k\rfloor}
\right\rceil.
```

For each $`k`$, the numerator counts the size-$`3^k`$ slots consumed by all sectors of size at least $`3^k`$. Each bin supplies at most $`\lfloor d/3^k\rfloor`$ such slots. Conversely, assign the sectors in decreasing sizes. When placing those of size $`3^k`$, all previous placements are multiples of that size, and the available slots equal the initial slot count less those already consumed. The stated inequalities guarantee that all sectors at the current size fit.

## Relation to delayed decoding

[Quantum-Delayed-Syndrome-Decoder](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder) supplies the timing question and a separate constructive answer for nonorthogonal site flags. In its repetition-code model the objective is to attain the optimal minimum logical error. Its linear-syndrome converse requires the same early instrument to work for all priors. Here the flag supports on correction conflicts are orthogonal and the zero-error requirement alone determines what the instrument must retain. The transported flag is a message chosen by the monitor, and the result fixes its dimension to the exact minimum. For example, five classical symbols can correct a single block with no coherent storage if the monitor is allowed the bigger alphabet. The displayed rates are worst-case exact storage rates for independent copies of the fixed encoder.

Ballester, Wehner, and Winter, [State Discrimination with Post-Measurement Information](https://arxiv.org/abs/quant-ph/0608014), Section V, give the rank-bounded postmeasurement framework. Meng and Ramamoorthy, [Quantum advantage in zero-error function computation with side information](https://arxiv.org/abs/2402.01549), identify the one-way zero-error graph communication cost. [Yu and Oh](https://doi.org/10.1103/PhysRevLett.108.030402) supply the rays, and [Mančinska and Roberson](https://arxiv.org/abs/1801.03542) describe the cone graph. The consequence here is the exact memory law and quantum–classical tradeoff for that graph realized by the given recovery code. The protocol happens to preserve every supplied flag state. Its converse requires only recovery on conflict edges.

The [finite verifier](../verification/README.md) checks the graph premises and the storage counts for small block numbers.
