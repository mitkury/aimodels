import { describe, expect, it } from 'vitest';
import { ValidatedModelSchema } from '../src/schemas/model';

describe('catalog context validation', () => {
  it.each([
    '128000',
    { type: 'token', total: -1 },
    { type: 'embedding', dimensions: -1 },
    { type: 'token', maxOuput: 4096 },
    { type: 'unknown', sizes: [], maxOutput: 1 },
  ])('rejects an unreadable direct or inherited context', (context) => {
    const variant = { id: 'variant', extends: 'base' };
    expect(ValidatedModelSchema.safeParse({ ...variant, overrides: { context } }).success).toBe(false);
    expect(ValidatedModelSchema.safeParse({ ...variant, context }).success).toBe(false);
  });

  it('accepts unknown limits, token extensions, and image contexts without a type', () => {
    const variant = { id: 'variant', extends: 'base' };
    for (const context of [
      { type: 'token', total: null, extended: { experimental: true } },
      { sizes: ['1024x1024'], maxOutput: 1 },
    ]) {
      expect(ValidatedModelSchema.safeParse({ ...variant, overrides: { context } }).success).toBe(true);
    }
  });
});
