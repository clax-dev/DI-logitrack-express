import { Injectable } from '@angular/core';
import { createClient } from '@supabase/supabase-js';

import { environment } from '../../environments/environment';
import type { PackagePriority, PackageStatus, WarehousePackage } from '../models/package.model';

import { PackageRepository } from './package.repository';

/** Fila tal cual la devuelve la tabla (snake_case, fecha como texto ISO, numeric como número). */
interface PackageRow {
  id: string;
  tracking_code: string;
  destination_hub: string;
  weight_kg: number;
  priority: PackagePriority;
  status: PackageStatus;
  created_at: string;
}

const TABLE = 'warehouse_packages';

/** Traduce la fila de BD al modelo de dominio: único sitio que conoce los nombres de columna. */
function toPackage(row: PackageRow): WarehousePackage {
  return {
    id: row.id,
    trackingCode: row.tracking_code,
    destinationHub: row.destination_hub,
    weightKg: Number(row.weight_kg),
    priority: row.priority,
    status: row.status,
    timestamp: new Date(row.created_at),
  };
}

/** Implementación real: lee y escribe en Supabase (PostgREST) con la clave publishable. */
@Injectable({ providedIn: 'root' })
export class SupabasePackageRepository extends PackageRepository {
  private readonly client = createClient(environment.supabaseUrl, environment.supabaseKey, {
    auth: { persistSession: false },
  });

  async findAll(): Promise<WarehousePackage[]> {
    const { data, error } = await this.client
      .from(TABLE)
      .select('id, tracking_code, destination_hub, weight_kg, priority, status, created_at')
      .order('created_at', { ascending: true })
      .returns<PackageRow[]>();

    if (error) throw new Error(`No se pudieron cargar los paquetes: ${error.message}`);
    return data.map(toPackage);
  }

  async updateStatus(id: string, status: PackageStatus): Promise<void> {
    // .select('id') obliga a devolver la fila: si RLS la bloquea, llega un array vacío
    // en vez de un error, y así lo detectamos.
    const { data, error } = await this.client.from(TABLE).update({ status }).eq('id', id).select('id');

    if (error) throw new Error(`No se pudo guardar el estado: ${error.message}`);
    if (!data?.length) throw new Error('El paquete no existe o no tienes permiso para modificarlo.');
  }
}
