import { TestBed } from '@angular/core/testing';

import type { PackageStatus } from '../models/package.model';
import { TRACKING_CODE_PATTERN } from '../models/package.model';

import { InMemoryPackageRepository } from './in-memory-package.repository';
import { MOCK_PACKAGES } from './package.mock';
import { PackageRepository } from './package.repository';
import { PackageService } from './package.service';

describe('PackageService', () => {
  let service: PackageService;
  let repository: InMemoryPackageRepository;

  beforeEach(async () => {
    TestBed.configureTestingModule({
      providers: [InMemoryPackageRepository, { provide: PackageRepository, useExisting: InMemoryPackageRepository }],
    });
    repository = TestBed.inject(InMemoryPackageRepository);
    service = TestBed.inject(PackageService);
    await service.ready;
  });

  it('carga los paquetes del repositorio', () => {
    expect(service.loading()).toBe(false);
    expect(service.packages().length).toBe(MOCK_PACKAGES.length);
  });

  it('todos los códigos cumplen el formato LTK-XXXX-ES', () => {
    for (const p of service.packages()) {
      expect(p.trackingCode).toMatch(TRACKING_CODE_PATTERN);
    }
  });

  it('actualiza el estado sin mutar el array original y lo persiste', async () => {
    const before = service.packages();
    const target = before.find((p) => p.status === 'IN_TRANSIT')!;

    const ok = await service.updateStatus(target.id, 'INSPECTED');

    expect(ok).toBe(true);
    expect(service.packages()).not.toBe(before);
    expect(service.packages().find((p) => p.id === target.id)?.status).toBe('INSPECTED');
    expect(target.status).toBe('IN_TRANSIT');
    expect((await repository.findAll()).find((p) => p.id === target.id)?.status).toBe('INSPECTED');
  });

  it('recalcula pendingCount al cambiar un estado', async () => {
    const pending = service.pendingCount();
    const target = service.packages().find((p) => p.status === 'IN_TRANSIT')!;

    await service.updateStatus(target.id, 'REJECTED');

    expect(service.pendingCount()).toBe(pending - 1);
  });

  it('devuelve false si el id no existe', async () => {
    expect(await service.updateStatus('no-existe', 'INSPECTED')).toBe(false);
  });

  it('deshace el cambio (rollback) y guarda el error si la BD falla', async () => {
    const target = service.packages().find((p) => p.status === 'IN_TRANSIT')!;
    repository.updateStatus = async (_id: string, _s: PackageStatus) => {
      throw new Error('sin conexión');
    };

    const ok = await service.updateStatus(target.id, 'INSPECTED');

    expect(ok).toBe(false);
    expect(service.packages().find((p) => p.id === target.id)?.status).toBe('IN_TRANSIT');
    expect(service.error()).toBe('sin conexión');
  });

  it('expone el error si la carga inicial falla', async () => {
    repository.findAll = async () => {
      throw new Error('BD pausada');
    };

    await service.load();

    expect(service.loading()).toBe(false);
    expect(service.error()).toBe('BD pausada');
  });
});
