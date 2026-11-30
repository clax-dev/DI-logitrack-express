import type { PackagePriority, PackageStatus } from '../models/package.model';

/**
 * Traducción de valores de dominio a presentación (textos y colores de Ionic).
 * Mantenerlo aquí evita condicionales en las plantillas y permite cambiar el aspecto
 * sin tocar ni el modelo ni el servicio.
 */

export const STATUS_LABEL: Readonly<Record<PackageStatus, string>> = {
  IN_TRANSIT: 'En tránsito',
  INSPECTED: 'Inspeccionado',
  REJECTED: 'Rechazado',
};

/** Color de la paleta Ionic asociado a cada estado. */
export const STATUS_COLOR: Readonly<Record<PackageStatus, string>> = {
  IN_TRANSIT: 'warning',
  INSPECTED: 'success',
  REJECTED: 'danger',
};

export const PRIORITY_LABEL: Readonly<Record<PackagePriority, string>> = {
  CRITICAL: 'Crítica',
  STANDARD: 'Estándar',
  LOW: 'Baja',
};

/** Opciones del filtro de prioridad (incluye "todas"). */
export type PriorityFilter = PackagePriority | 'ALL';

export const PRIORITY_FILTER_OPTIONS: readonly { value: PriorityFilter; label: string }[] = [
  { value: 'ALL', label: 'Todas' },
  { value: 'CRITICAL', label: PRIORITY_LABEL.CRITICAL },
  { value: 'STANDARD', label: PRIORITY_LABEL.STANDARD },
  { value: 'LOW', label: PRIORITY_LABEL.LOW },
];
