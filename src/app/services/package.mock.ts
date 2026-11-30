import type { WarehousePackage } from '../models/package.model';

/**
 * Datos simulados de la cinta transportadora (sustituyen a una API REST).
 * `Object.freeze` hace el array inmutable en tiempo de ejecución y `readonly` en compilación.
 */
export const MOCK_PACKAGES: readonly WarehousePackage[] = Object.freeze([
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e01',
    trackingCode: 'LTK-A7K2-ES',
    destinationHub: 'Madrid · Coslada',
    weightKg: 12.4,
    priority: 'CRITICAL',
    status: 'IN_TRANSIT',
    timestamp: new Date('2026-11-28T07:42:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e02',
    trackingCode: 'LTK-B3M9-ES',
    destinationHub: 'Barcelona · Zona Franca',
    weightKg: 3.1,
    priority: 'STANDARD',
    status: 'INSPECTED',
    timestamp: new Date('2026-11-28T07:45:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e03',
    trackingCode: 'LTK-C5P1-ES',
    destinationHub: 'Valencia · Ribarroja',
    weightKg: 27.8,
    priority: 'LOW',
    status: 'REJECTED',
    timestamp: new Date('2026-11-28T07:51:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e04',
    trackingCode: 'LTK-D8Q4-ES',
    destinationHub: 'Sevilla · Majarabique',
    weightKg: 0.9,
    priority: 'CRITICAL',
    status: 'IN_TRANSIT',
    timestamp: new Date('2026-11-28T07:58:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e05',
    trackingCode: 'LTK-E2R6-ES',
    destinationHub: 'Zaragoza · Plaza',
    weightKg: 15.0,
    priority: 'STANDARD',
    status: 'IN_TRANSIT',
    timestamp: new Date('2026-11-28T08:03:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e06',
    trackingCode: 'LTK-F9T3-ES',
    destinationHub: 'Bilbao · Arasur',
    weightKg: 6.7,
    priority: 'LOW',
    status: 'INSPECTED',
    timestamp: new Date('2026-11-28T08:10:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e07',
    trackingCode: 'LTK-G4W8-ES',
    destinationHub: 'Madrid · Coslada',
    weightKg: 42.3,
    priority: 'STANDARD',
    status: 'IN_TRANSIT',
    timestamp: new Date('2026-11-28T08:14:00'),
  },
  {
    id: '3f6c1f0e-8a2b-4c1d-9e3f-1a2b3c4d5e08',
    trackingCode: 'LTK-H1Z5-ES',
    destinationHub: 'Málaga · Guadalhorce',
    weightKg: 2.2,
    priority: 'CRITICAL',
    status: 'IN_TRANSIT',
    timestamp: new Date('2026-11-28T08:20:00'),
  },
]);
