import { TestBed } from '@angular/core/testing';

import { MOCK_PACKAGES } from './package.mock';
import { ResilientPackageRepository } from './resilient-package.repository';
import { SupabasePackageRepository } from './supabase-package.repository';

describe('ResilientPackageRepository', () => {
  function setup(findAll: () => Promise<unknown>): ResilientPackageRepository {
    TestBed.configureTestingModule({
      providers: [{ provide: SupabasePackageRepository, useValue: { findAll, updateStatus: async () => undefined } }],
    });
    return TestBed.inject(ResilientPackageRepository);
  }

  it('usa Supabase cuando responde (modo online)', async () => {
    const repo = setup(async () => [MOCK_PACKAGES[0]]);

    expect(await repo.findAll()).toEqual([MOCK_PACKAGES[0]]);
    expect(repo.mode()).toBe('online');
  });

  it('pasa a datos de demostración si Supabase falla (proyecto pausado)', async () => {
    const repo = setup(async () => {
      throw new Error('Failed to fetch');
    });

    const packages = await repo.findAll();

    expect(packages.length).toBe(MOCK_PACKAGES.length);
    expect(repo.mode()).toBe('demo');
  });

  it('en modo demo los cambios se guardan en memoria, no en Supabase', async () => {
    const repo = setup(async () => {
      throw new Error('Failed to fetch');
    });
    await repo.findAll();
    const target = MOCK_PACKAGES.find((p) => p.status === 'IN_TRANSIT')!;

    await repo.updateStatus(target.id, 'REJECTED');

    expect((await repo.findAll()).find((p) => p.id === target.id)?.status).toBe('REJECTED');
  });
});
