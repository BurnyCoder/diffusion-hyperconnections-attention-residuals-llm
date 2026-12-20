// Node's built-in runner checks the actual browser policies without downloading any weights.
// https://nodejs.org/api/test.html
import test from "node:test";
import assert from "node:assert/strict";
import { allowedPairs, generate, draw, choose, contextText } from "../docs/chat-sampling.js";

test("the three inference layouts expose exactly the trained keys", () => {
  for (const kind of ["ar", "block", "masked"]) {
    const mask = allowedPairs(kind, 48);
    for (let q = 0; q < 48; q++) {
      for (let k = 0; k < 48; k++) {
        const expected = kind === "masked" || (kind === "ar" ? k <= q : (k >> 4) <= (q >> 4));
        assert.equal(mask[q * 48 + k], Number(expected));
      }
    }
  }
});

test("confidence uses normalized probabilities, stable ties and only missing positions", () => {
  const values = [[40, 40], [0, -4], [-4, 0], [13, 2]].map(a => new Float32Array(a));
  assert.deepEqual(choose(values, [0, 1, 2], "confidence1"), [1]);
  assert.deepEqual(choose(values, [0, 1, 2], "confidence4"), [1, 2, 0]);
  assert.deepEqual(choose(values, [0, 2, 3], "left"), [0]);
  assert.equal(draw(values[2], 0), 1);
  assert.throws(() => draw([NaN, 0], 1));
});

test("generation never rewrites prompt tokens or leaks the next block", async () => {
  for (const family of ["ar", "masked", "block"]) {
    for (const n of [1, 7, 16, 95, 96]) {
      const prefix = new Array(n).fill(2);
      const sizes = [], frames = [];
      const forward = async (ids, indices) => {
        sizes.push(ids.length);
        assert.ok(ids.length <= 128);
        if (family === "ar") assert.equal(ids[0], 4094);
        const offset = Number(family === "ar");
        assert.deepEqual(ids.slice(offset, n + offset), prefix);
        if (family === "block") {
          assert.equal(ids.length % 16, 0);
          assert.ok(!ids.slice(0, -16).includes(4095));
        }
        return indices.map(() => [0, 1]);
      };
      const tokens = await generate({family, prefix, length: 32, rule: "left", temperature: 0},
        forward, state => frames.push(state));
      assert.deepEqual(tokens, new Array(32).fill(1));
      assert.equal(frames.length, 32);
      assert.equal(sizes.at(-1), family === "block" ? Math.ceil((n + 32) / 16) * 16 : n + 32);
      assert.equal(sizes[0], family === "ar" ? n + 1 : family === "masked" ? n + 32 : Math.ceil((n + 1) / 16) * 16);
    }
  }
});

test("follow-ups use earlier text without changing raw story prompts", () => {
  const history = [{input: "A question?", output: "A reply."}];
  const text = contextText(history, "What now?", "dialogue");
  for (const line of ["A question?", "A reply.", "What now?"]) assert.ok(text.includes(line));
  assert.equal(contextText([], "One  day ", "story"), "One  day ");
  assert.equal(contextText([{input:"A",output:" little",mode:"story"}], "", "dialogue", true), "A little");
  assert.equal(contextText([{input:"A",output:" little",mode:"story"}], "new", "story"), "A little\nnew");
});
