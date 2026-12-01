import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import type { z } from 'zod';
import { ModelCollectionSchema, type Model, type ModelCollection } from './model';
import { ProviderSourceSchema, type ProviderSource } from './provider';
import { OrganizationsMapSchema } from './organization';

const dataDir = fileURLToPath(new URL('../../../data/', import.meta.url));

function readCatalogFile<T>(file: string, schema: z.ZodType<T, z.ZodTypeDef, unknown>): T | undefined {
  try {
    const source = JSON.parse(readFileSync(join(dataDir, file), 'utf8'));
    return schema.parse(source);
  } catch (error) {
    console.error(`Invalid catalog file ${file}:`, error instanceof Error ? error.message : error);
    return undefined;
  }
}

function readCollections<T>(directory: string, schema: z.ZodType<T, z.ZodTypeDef, unknown>) {
  const records: { file: string; data: T }[] = [];
  let valid = true;
  for (const file of readdirSync(join(dataDir, directory)).filter(file => file.endsWith('.json'))) {
    const data = readCatalogFile(join(directory, file), schema);
    if (data === undefined) valid = false;
    else records.push({ file, data });
  }
  return valid ? records : undefined;
}

function validateRelationships(
  orgs: z.infer<typeof OrganizationsMapSchema>,
  collections: { file: string; data: ModelCollection }[],
  providers: { file: string; data: ProviderSource }[],
) {
  let ok = true;
  const fail = (message: string) => {
    ok = false;
    console.error(`Data relationship validation failed: ${message}`);
  };

  const creatorFiles = new Map<string, string>();
  const modelsById = new Map<string, { creator: string; file: string; model: Model }>();

  for (const { file, data } of collections) {
    const existingCreatorFile = creatorFiles.get(data.creator);
    if (existingCreatorFile) {
      fail(`duplicate creator '${data.creator}' in ${existingCreatorFile} and ${file}`);
    } else {
      creatorFiles.set(data.creator, file);
    }

    if (!orgs[data.creator]) {
      fail(`${file} references unknown creator '${data.creator}'`);
    }

    for (const model of data.models) {
      const existing = modelsById.get(model.id);
      if (existing) {
        fail(`duplicate model ID '${model.id}' in ${existing.file} and ${file}`);
      } else {
        modelsById.set(model.id, { creator: data.creator, file, model });
      }
    }
  }

  const identifiers = new Map<string, string>();
  for (const modelId of modelsById.keys()) identifiers.set(modelId, `model '${modelId}'`);

  for (const { creator, model, file } of modelsById.values()) {
    if (model.extends) {
      const base = modelsById.get(model.extends);
      if (!base) {
        fail(`${file} model '${model.id}' extends missing model '${model.extends}'`);
      } else if (base.creator !== creator) {
        fail(`${file} model '${model.id}' extends model from different creator '${base.creator}'`);
      }
    }

    const aliases = model.aliases ?? model.overrides?.aliases ?? [];
    for (const alias of aliases) {
      const existing = identifiers.get(alias);
      if (existing) {
        fail(`identifier '${alias}' for model '${model.id}' collides with ${existing}`);
      } else {
        identifiers.set(alias, `alias of '${model.id}'`);
      }
    }
  }

  const visited = new Set<string>();
  const visiting = new Set<string>();
  const visitModel = (modelId: string, path: string[]) => {
    if (visited.has(modelId)) return;
    if (visiting.has(modelId)) {
      fail(`circular model inheritance: ${[...path, modelId].join(' -> ')}`);
      return;
    }

    visiting.add(modelId);
    const baseId = modelsById.get(modelId)?.model.extends;
    if (baseId && modelsById.has(baseId)) visitModel(baseId, [...path, modelId]);
    visiting.delete(modelId);
    visited.add(modelId);
  };
  for (const modelId of modelsById.keys()) visitModel(modelId, []);

  const providerIds = new Map<string, string>();
  for (const { file, data: provider } of providers) {
    const existingProvider = providerIds.get(provider.id);
    if (existingProvider) {
      fail(`duplicate provider ID '${provider.id}' in ${existingProvider} and ${file}`);
    } else {
      providerIds.set(provider.id, file);
    }

    const resolvedProviderIds = new Map<string, string>();
    for (const entry of provider.models ?? []) {
      if (!creatorFiles.has(entry.creator)) {
        fail(`${file} references unknown model creator '${entry.creator}'`);
        continue;
      }

      const creatorModels = [...modelsById.values()].filter(item => item.creator === entry.creator);
      const included = creatorModels.filter(({ model }) =>
        entry.include === 'all'
          ? !(entry.exclude ?? []).includes(model.id)
          : entry.include.includes(model.id)
      );

      for (const referencedId of [
        ...(Array.isArray(entry.include) ? entry.include : []),
        ...(entry.exclude ?? []),
        ...Object.keys(entry.idOverrides ?? {}),
      ]) {
        const referenced = modelsById.get(referencedId);
        if (!referenced) {
          fail(`${file} references missing model '${referencedId}'`);
        } else if (referenced.creator !== entry.creator) {
          fail(`${file} maps '${referencedId}' under the wrong creator '${entry.creator}'`);
        }
      }

      for (const { model } of included) {
        const resolvedId = entry.idOverrides?.[model.id] ?? `${entry.idPrefix ?? ''}${model.id}`;
        const existingModel = resolvedProviderIds.get(resolvedId);
        if (existingModel) {
          fail(
            `${file} resolves both '${existingModel}' and '${model.id}' to provider ID '${resolvedId}'`
          );
        } else {
          resolvedProviderIds.set(resolvedId, model.id);
        }
      }
    }
  }

  return ok;
}

function main() {
  const collections = readCollections('models', ModelCollectionSchema);
  const providers = readCollections('providers', ProviderSourceSchema);
  const orgs = readCatalogFile('orgs.json', OrganizationsMapSchema);
  if (!collections || !providers || !orgs || !validateRelationships(orgs, collections, providers)) {
    console.error('❌ Data validation failed');
    process.exit(1);
  } else {
    console.log('✅ Data validation passed');
  }
}

main();
