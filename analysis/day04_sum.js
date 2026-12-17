// Offline reconstruction. Run with node analysis/day04_sum.js.
const assert = require("node:assert/strict");

function answer(prompt) {
  const match = prompt.match(/SUM UP THESE VALUES\s*(\d+)\s*\+\s*(\d+)/i);
  if (!match) throw new Error("Cannot identify the two operands");
  return String(Number(match[1]) + Number(match[2]));
}

const sample = "Sum up these values\n124 + 891";
assert.equal(answer(sample), "1015");
assert.throws(() => answer("Waiting for next round"));
console.log(answer(sample));
