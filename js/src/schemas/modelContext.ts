import { z } from 'zod';

const count = z.number().int().min(0).max(Number.MAX_SAFE_INTEGER);

const BaseContextSchema = z.object({
  type: z.string(),
}).strict();

export const TokenContextSchema = BaseContextSchema.extend({
  type: z.literal('token'),
  total: count.nullable().optional(),
  maxOutput: count.nullable().optional(),
  outputIsFixed: z.union([z.number().int().safe(), z.boolean()]).optional(),
  extended: z.record(z.string(), z.unknown()).optional(),
});

export const CharacterContextSchema = BaseContextSchema.extend({
  type: z.literal('character'),
  total: count.nullable().optional(),
  maxOutput: count.nullable().optional(),
});

// In data, image generation contexts are objects without a type but with fields
export const ImageGenerationContextSchema = z.object({
  maxOutput: count,
  sizes: z.array(z.string()),
  qualities: z.array(z.string()).optional(),
}).strict();

// Audio contexts in data mimic token shape with explicit type and total/maxOutput
export const AudioInputContextSchema = BaseContextSchema.extend({
  type: z.literal('audio-in'),
  total: count.nullable().optional(),
  maxOutput: count.nullable().optional(),
});

export const AudioOutputContextSchema = BaseContextSchema.extend({
  type: z.literal('audio-out'),
  total: count.nullable().optional(),
  maxOutput: count.nullable().optional(),
});

export const EmbeddingContextSchema = BaseContextSchema.extend({
  type: z.literal('embedding'),
  total: count.nullable().optional(),
  unit: z.string().optional(),
  dimensions: count,
  embeddingType: z.string().optional(),
  normalized: z.boolean().optional(),
});

export const ModelContextSchema = z.union([
  z.discriminatedUnion('type', [
    TokenContextSchema,
    CharacterContextSchema,
    AudioInputContextSchema,
    AudioOutputContextSchema,
    EmbeddingContextSchema,
  ]),
  ImageGenerationContextSchema,
]);

export type ModelContext = z.infer<typeof ModelContextSchema>;