import { Injectable, computed, inject, signal } from '@angular/core';

import type { PackageStatus, WarehousePackage } from '../models/package.model';

import { PackageRepository } from './package.repository';

/**
 * Fuente única de verdad de los paquetes en la UI (patrón store con Signals).
 *
 * - Los datos vienen de un PackageRepository (Supabase en producción). El servicio
 *   no sabe cuál: solo pide "dame los paquetes" y "guarda este estado".
 * - El estado vive en signals privados y se expone en solo lectura.
 * - Cada cambio crea un array nuevo (inmutabilidad): Angular detecta el cambio por
 *   referencia y repinta solo lo que depende de él.
 */
@Injectable({ providedIn: 'root' })
export class PackageService {
  private readonly repository = inject(PackageRepository);

  private readonly _packages = signal<readonly WarehousePackage[]>([]);
  private readonly _loading = signal(true);
  private readonly _error = signal<string | null>(null);

  /** Lista de paquetes en solo lectura. */
  readonly packages = this._packages.asReadonly();
  /** true mientras llega la primera respuesta de la base de datos. */
  readonly loading = this._loading.asReadonly();
  /** Último error de carga o guardado (null si todo fue bien). */
  readonly error = this._error.asReadonly();
  /** 'online' = base de datos real · 'demo' = la BD no respondió y se muestran datos de demostración. */
  readonly mode = this.repository.mode;

  /** Paquetes que aún esperan inspección (estado derivado, se recalcula solo). */
  readonly pendingCount = computed(() => this._packages().filter((p) => p.status === 'IN_TRANSIT').length);

  /** Promesa de la carga inicial: los tests (y quien lo necesite) pueden esperarla. */
  readonly ready: Promise<void>;

  constructor() {
    this.ready = this.load();
  }

  /** Pide los paquetes al repositorio. No lanza: el fallo queda en `error()` para la vista. */
  async load(): Promise<void> {
    this._loading.set(true);
    this._error.set(null);
    try {
      this._packages.set(await this.repository.findAll());
    } catch (e) {
      this._error.set(e instanceof Error ? e.message : 'Error desconocido al cargar los paquetes.');
    } finally {
      this._loading.set(false);
    }
  }

  /**
   * Cambia el estado de un paquete con actualización optimista:
   * 1. la UI cambia al instante (el operario no espera a la red),
   * 2. se guarda en la base de datos,
   * 3. si falla, se deshace el cambio y se informa del error.
   * @returns `true` si el cambio quedó guardado.
   */
  async updateStatus(id: string, newStatus: PackageStatus): Promise<boolean> {
    const previousStatus = this._packages().find((p) => p.id === id)?.status;
    if (!previousStatus) return false;

    this._error.set(null);
    this.setStatusLocally(id, newStatus);

    try {
      await this.repository.updateStatus(id, newStatus);
      return true;
    } catch (e) {
      // Rollback solo de ESE paquete: si mientras tanto cambió otro, no se pierde.
      this.setStatusLocally(id, previousStatus);
      this._error.set(e instanceof Error ? e.message : 'Error desconocido al guardar.');
      return false;
    }
  }

  private setStatusLocally(id: string, status: PackageStatus): void {
    this._packages.update((list) => list.map((p) => (p.id === id ? { ...p, status } : p)));
  }
}
