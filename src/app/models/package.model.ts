/**
 * Modelo de dominio de LogiTrack Express.
 *
 * Solo contiene tipos: no importa nada de Angular ni de Ionic, así que la capa de
 * datos y la de presentación dependen de él, pero él no depende de ninguna.
 */

/** Prioridad de manipulación asignada en origen. */
export type PackagePriority = 'CRITICAL' | 'STANDARD' | 'LOW';

/** Estado del paquete dentro del flujo de inspección en cinta. */
export type PackageStatus = 'IN_TRANSIT' | 'INSPECTED' | 'REJECTED';

/** Paquete que llega a la cinta transportadora del almacén. */
export interface WarehousePackage {
  /** Identificador único (UUID v4). */
  readonly id: string;
  /** Código de seguimiento con formato LTK-XXXX-ES. */
  readonly trackingCode: string;
  /** Hub logístico de destino. */
  readonly destinationHub: string;
  /** Peso en kilogramos. */
  readonly weightKg: number;
  readonly priority: PackagePriority;
  readonly status: PackageStatus;
  /** Momento de entrada en la cinta. */
  readonly timestamp: Date;
}

/** Evento que emite el componente hijo cuando el operario cambia el estado de un paquete. */
export interface StatusChange {
  readonly id: string;
  readonly newStatus: PackageStatus;
}

/** Formato oficial del código de seguimiento: LTK-XXXX-ES (X = dígito o letra mayúscula). */
export const TRACKING_CODE_PATTERN = /^LTK-[A-Z0-9]{4}-ES$/;
