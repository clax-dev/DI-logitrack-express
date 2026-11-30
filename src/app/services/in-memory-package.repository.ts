import { Injectable } from '@angular/core';

import type { PackageStatus, WarehousePackage } from '../models/package.model';

import { MOCK_PACKAGES } from './package.mock';
import { PackageRepository } from './package.repository';

/**
 * Implementación en memoria (sin red) para los tests unitarios.
 * Demuestra que el servicio no sabe de dónde vienen los datos: se cambia un provider y listo.
 */
@Injectable()
export class InMemoryPackageRepository extends PackageRepository {
  private rows: WarehousePackage[] = [...MOCK_PACKAGES];

  async findAll(): Promise<WarehousePackage[]> {
    return [...this.rows];
  }

  async updateStatus(id: string, status: PackageStatus): Promise<void> {
    if (!this.rows.some((p) => p.id === id)) throw new Error('El paquete no existe.');
    this.rows = this.rows.map((p) => (p.id === id ? { ...p, status } : p));
  }
}
