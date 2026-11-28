import { TestBed } from '@angular/core/testing';

import { TRACKING_CODE_PATTERN } from '../models/package.model';

import { MOCK_PACKAGES } from './package.mock';
import { PackageService } from './package.service';

describe('PackageService', () => {
  let service: PackageService;

  beforeEach(() => {
    service = TestBed.inject(PackageService);
  });

  it('carga los paquetes simulados', () => {
    expect(service.packages().length).toBe(MOCK_PACKAGES.length);
  });

  it('todos los códigos cumplen el formato LTK-XXXX-ES', () => {
    for (const p of service.packages()) {
      expect(p.trackingCode).toMatch(TRACKING_CODE_PATTERN);
    }
  });

  it('actualiza el estado sin mutar el array original (inmutabilidad)', () => {
    const before = service.packages();
    const target = before.find((p) => p.status === 'IN_TRANSIT')!;

    const ok = service.updateStatus(target.id, 'INSPECTED');

    expect(ok).toBe(true);
    expect(service.packages()).not.toBe(before);
    expect(service.packages().find((p) => p.id === target.id)?.status).toBe('INSPECTED');
    expect(target.status).toBe('IN_TRANSIT');
  });

  it('recalcula pendingCount al cambiar un estado', () => {
    const pending = service.pendingCount();
    const target = service.packages().find((p) => p.status === 'IN_TRANSIT')!;

    service.updateStatus(target.id, 'REJECTED');

    expect(service.pendingCount()).toBe(pending - 1);
  });

  it('devuelve false si el id no existe', () => {
    expect(service.updateStatus('no-existe', 'INSPECTED')).toBe(false);
  });
});
