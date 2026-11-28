import { DatePipe, DecimalPipe } from '@angular/common';
import { ChangeDetectionStrategy, Component, EventEmitter, Output, computed, input } from '@angular/core';
import { IonBadge, IonButton, IonIcon, IonLabel } from '@ionic/angular';
import { addIcons } from 'ionicons';
import { checkmarkCircleOutline, closeCircleOutline } from 'ionicons/icons';

import type { PackageStatus, StatusChange, WarehousePackage } from '../../models/package.model';
import { PRIORITY_LABEL, STATUS_COLOR, STATUS_LABEL } from '../../shared/package-ui';

/**
 * Tarjeta de paquete: componente de presentación ("dumb component").
 *
 * - Entrada: recibe el paquete por `input()` (Signal) y no conoce ningún servicio.
 * - Salida: cuando el operario pulsa un botón solo EMITE la intención (`statusChange`);
 *   decidir qué hacer con ella es responsabilidad del padre.
 * Así se puede reutilizar en otra pantalla (histórico, tablet de muelle…) sin cambios.
 */
@Component({
  selector: 'app-package-card',
  templateUrl: './package-card.component.html',
  styleUrls: ['./package-card.component.scss'],
  changeDetection: ChangeDetectionStrategy.OnPush,
  imports: [DatePipe, DecimalPipe, IonLabel, IonBadge, IonButton, IonIcon],
})
export class PackageCardComponent {
  /** Paquete a representar (obligatorio y de solo lectura para el hijo). */
  readonly pkg = input.required<WarehousePackage>();

  /** Notifica al padre el nuevo estado elegido por el operario. */
  @Output() readonly statusChange = new EventEmitter<StatusChange>();

  // Estado derivado: se recalcula solo cuando cambia el input
  readonly statusLabel = computed(() => STATUS_LABEL[this.pkg().status]);
  readonly statusColor = computed(() => STATUS_COLOR[this.pkg().status]);
  readonly priorityLabel = computed(() => PRIORITY_LABEL[this.pkg().priority]);

  constructor() {
    addIcons({ checkmarkCircleOutline, closeCircleOutline });
  }

  /** Emite el cambio solo si es un cambio real (evita eventos redundantes). */
  mark(newStatus: PackageStatus): void {
    if (this.pkg().status === newStatus) return;
    this.statusChange.emit({ id: this.pkg().id, newStatus });
  }
}
