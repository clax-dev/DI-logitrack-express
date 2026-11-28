import type { WarehousePackage } from '../models/package.model';

import type { PriorityFilter } from './package-ui';

/** Criterios de filtrado de la lista de recepción. */
export interface PackageFilterCriteria {
  /** Término ya normalizado (sin espacios y en mayúsculas). */
  readonly term: string;
  readonly priority: PriorityFilter;
}

/** Normaliza lo que escribe el operario: " ltk-a7 " → "LTK-A7". */
export function normalizeTerm(raw: string | null | undefined): string {
  return (raw ?? '').trim().toUpperCase();
}

/**
 * Función pura: mismo input → mismo output, sin efectos secundarios ni suscripciones.
 * Se puede probar sin Angular y reutilizar en cualquier vista.
 */
export function filterPackages(
  packages: readonly WarehousePackage[],
  { term, priority }: PackageFilterCriteria,
): readonly WarehousePackage[] {
  return packages.filter(
    (p) => (priority === 'ALL' || p.priority === priority) && (term === '' || p.trackingCode.includes(term)),
  );
}
