import type { Signal } from '@angular/core';
import { signal } from '@angular/core';

import type { PackageStatus, WarehousePackage } from '../models/package.model';

/**
 * Contrato de acceso a datos de paquetes (equivalente a un DAO en Java).
 *
 * El servicio depende de esta abstracción, no de Supabase. Se usa una clase abstracta
 * (y no una interface) porque Angular necesita un valor en tiempo de ejecución como
 * token de inyección: `{ provide: PackageRepository, useClass: ... }`.
 *
 * Implementaciones:
 * - SupabasePackageRepository → producción (tabla warehouse_packages).
 * - InMemoryPackageRepository → tests (datos simulados, sin red).
 */
export abstract class PackageRepository {
  /**
   * De dónde salen los datos ahora mismo: 'online' (base de datos real) o 'demo'
   * (datos de demostración porque la BD no respondió). Por defecto, 'online'.
   */
  readonly mode: Signal<'online' | 'demo'> = signal<'online' | 'demo'>('online').asReadonly();

  /** Devuelve todos los paquetes, del más antiguo al más reciente. */
  abstract findAll(): Promise<WarehousePackage[]>;

  /** Persiste el nuevo estado. Lanza un error si no se pudo guardar. */
  abstract updateStatus(id: string, status: PackageStatus): Promise<void>;
}
