import { Injectable, computed, signal } from '@angular/core';

import type { PackageStatus, WarehousePackage } from '../models/package.model';
import { MOCK_PACKAGES } from './package.mock';

/**
 * Fuente única de verdad de los paquetes (patrón store con Signals).
 *
 * - El estado vive en un `signal` privado: nadie fuera del servicio puede escribirlo.
 * - Se expone en solo lectura (`asReadonly`) para que las vistas solo lo consuman.
 * - Cada cambio crea un array nuevo (inmutabilidad): Angular detecta el cambio por
 *   referencia y repinta solo lo que depende de él.
 */
@Injectable({ providedIn: 'root' })
export class PackageService {
  private readonly _packages = signal<readonly WarehousePackage[]>(MOCK_PACKAGES);

  /** Lista de paquetes en solo lectura. */
  readonly packages = this._packages.asReadonly();

  /** Paquetes que aún esperan inspección (estado derivado, se recalcula solo). */
  readonly pendingCount = computed(
    () => this._packages().filter((p) => p.status === 'IN_TRANSIT').length,
  );

  /**
   * Cambia el estado de un paquete sin mutar el array original.
   * @returns `true` si el paquete existía y se actualizó.
   */
  updateStatus(id: string, newStatus: PackageStatus): boolean {
    let found = false;
    this._packages.update((list) =>
      list.map((p) => {
        if (p.id !== id) return p;
        found = true;
        return { ...p, status: newStatus };
      }),
    );
    return found;
  }
}
