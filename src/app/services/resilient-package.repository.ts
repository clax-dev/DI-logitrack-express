import { Injectable, inject, signal } from '@angular/core';

import type { PackageStatus, WarehousePackage } from '../models/package.model';

import { InMemoryPackageRepository } from './in-memory-package.repository';
import { PackageRepository } from './package.repository';
import { SupabasePackageRepository } from './supabase-package.repository';

/** Si Supabase no contesta en este tiempo, se considera caído. */
const TIMEOUT_MS = 8000;

function withTimeout<T>(promise: Promise<T>, ms: number): Promise<T> {
  return new Promise<T>((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error(`La base de datos no respondió en ${ms / 1000} s.`)), ms);
    promise.then(
      (value) => {
        clearTimeout(timer);
        resolve(value);
      },
      (error: unknown) => {
        clearTimeout(timer);
        reject(error);
      },
    );
  });
}

/**
 * Repositorio con plan B (patrón Decorator / Fallback).
 *
 * Intenta Supabase; si no responde (proyecto pausado, sin red, timeout), cambia a los
 * datos de demostración en memoria y lo indica con `mode()`, para que la app nunca se
 * quede en blanco delante del usuario. Una vez en modo demo, los cambios se guardan solo
 * en memoria hasta que se reintente la carga y Supabase vuelva a responder.
 */
@Injectable({ providedIn: 'root' })
export class ResilientPackageRepository extends PackageRepository {
  private readonly primary = inject(SupabasePackageRepository);
  private readonly fallback = new InMemoryPackageRepository();

  private readonly _mode = signal<'online' | 'demo'>('online');
  override readonly mode = this._mode.asReadonly();

  async findAll(): Promise<WarehousePackage[]> {
    try {
      const packages = await withTimeout(this.primary.findAll(), TIMEOUT_MS);
      this._mode.set('online');
      return packages;
    } catch (error) {
      console.warn('[LogiTrack] Supabase no disponible, se usan datos de demostración.', error);
      this._mode.set('demo');
      return this.fallback.findAll();
    }
  }

  updateStatus(id: string, status: PackageStatus): Promise<void> {
    const target = this._mode() === 'online' ? this.primary : this.fallback;
    return withTimeout(target.updateStatus(id, status), TIMEOUT_MS);
  }
}
