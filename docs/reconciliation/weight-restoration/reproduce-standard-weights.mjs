import { readFileSync } from "node:fs";

const inputUrl = new URL("./bradley-terry-input.json", import.meta.url);
const input = JSON.parse(readFileSync(inputUrl, "utf8"));
const ids = input.dimensions.map(({ id }) => id);
const index = new Map(ids.map((id, position) => [id, position]));
const wins = Array.from({ length: ids.length }, () =>
  Array.from({ length: ids.length }, () => 0),
);

for (const comparison of input.comparisons) {
  const first = index.get(comparison.first);
  const second = index.get(comparison.second);
  if (first === undefined || second === undefined || first === second) {
    throw new Error(`Invalid comparison: ${JSON.stringify(comparison)}`);
  }
  if (comparison.relation === ">") {
    wins[first][second] = 1.5;
    wins[second][first] = 0.5;
  } else if (comparison.relation === "=") {
    wins[first][second] = 1;
    wins[second][first] = 1;
  } else {
    throw new Error(`Unsupported relation: ${comparison.relation}`);
  }
}

const expectedPairCount = (ids.length * (ids.length - 1)) / 2;
if (input.comparisons.length !== expectedPairCount) {
  throw new Error(`Expected ${expectedPairCount} pairs, received ${input.comparisons.length}`);
}

let strength = Array.from({ length: ids.length }, () => 1 / ids.length);
let iterations = 0;
let maxDelta = Number.POSITIVE_INFINITY;

for (; iterations < 100_000 && maxDelta > 1e-16; iterations += 1) {
  const next = strength.map((_, i) => {
    const totalWins = wins[i].reduce((sum, value) => sum + value, 0);
    const denominator = strength.reduce((sum, _value, j) => {
      if (i === j) return sum;
      const pairTotal = wins[i][j] + wins[j][i];
      return sum + pairTotal / (strength[i] + strength[j]);
    }, 0);
    return totalWins / denominator;
  });
  const normalizer = next.reduce((sum, value) => sum + value, 0);
  const normalized = next.map((value) => value / normalizer);
  maxDelta = Math.max(
    ...normalized.map((value, i) => Math.abs(value - strength[i])),
  );
  strength = normalized;
}

if (iterations === 100_000) throw new Error("Bradley-Terry fit did not converge");

const weights = Object.fromEntries(
  ids.map((id, i) => [id, strength[i] * 100]),
);
const displayWeights = Object.fromEntries(
  ids.map((id) => [id, Math.round(weights[id] * 100) / 100]),
);

for (const id of ids) {
  if (displayWeights[id] !== input.expectedDisplayWeightPercent[id]) {
    throw new Error(
      `${id}: expected ${input.expectedDisplayWeightPercent[id]}, reproduced ${displayWeights[id]}`,
    );
  }
}

const output = {
  method: "Bradley-Terry maximum-likelihood fit by MM iteration",
  pairCount: input.comparisons.length,
  smoothing: input.smoothing.description,
  convergence: { iterations, maxDelta },
  calculationWeightPercent: weights,
  displayWeightPercent: displayWeights,
  calculationSumPercent: Object.values(weights).reduce((sum, value) => sum + value, 0),
  displaySumPercent: Object.values(displayWeights).reduce((sum, value) => sum + value, 0),
};

console.log(JSON.stringify(output, null, 2));
