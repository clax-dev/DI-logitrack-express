import { Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import {
  IonBadge,
  IonContent,
  IonHeader,
  IonIcon,
  IonItem,
  IonItemOption,
  IonItemOptions,
  IonItemSliding,
  IonList,
  IonSearchbar,
  IonSelect,
  IonSelectOption,
  IonTitle,
  IonToolbar,
} from '@ionic/angular';
import { addIcons } from 'ionicons';
import { checkmarkCircleOutline, closeCircleOutline, cubeOutline } from 'ionicons/icons';

import { PackageCardComponent } from '../components/package-card/package-card.component';
import type { PackageStatus, StatusChange } from '../models/package.model';
import { PackageService } from '../services/package.service';
import { filterPackages, normalizeTerm } from '../shared/package-filter';
import type { PriorityFilter } from '../shared/package-ui';
import { PRIORITY_FILTER_OPTIONS } from '../shared/package-ui';

/**
 * Vista principal (ViewModel de la pantalla de recepción).
 * No guarda paquetes: los lee del servicio y solo añade estado de UI (búsqueda y filtro).
 */
@Component({
  selector: 'app-home',
  templateUrl: 'home.page.html',
  styleUrls: ['home.page.scss'],
  imports: [
    FormsModule,
    IonHeader,
    IonToolbar,
    IonTitle,
    IonContent,
    IonSelect,
    IonSelectOption,
    IonSearchbar,
    IonList,
    IonItemSliding,
    IonItem,
    IonItemOptions,
    IonItemOption,
    IonBadge,
    IonIcon,
    PackageCardComponent,
  ],
})
export class HomePage {
  private readonly packageService = inject(PackageService);

  // Estado de UI enlazado en dos direcciones con [(ngModel)]
  readonly searchTerm = signal('');
  readonly priorityFilter = signal<PriorityFilter>('ALL');

  // Diccionarios de presentación expuestos a la plantilla
  readonly priorityOptions = PRIORITY_FILTER_OPTIONS;

  readonly pendingCount = this.packageService.pendingCount;

  /**
   * Término normalizado. `computed` solo propaga si el valor CAMBIA (igualdad por defecto),
   * así que "ltk" → "LTK " no recalcula la lista: equivale a distinctUntilChanged.
   */
  private readonly normalizedTerm = computed(() => normalizeTerm(this.searchTerm()));

  /**
   * Lista visible derivada de tres fuentes (servicio + búsqueda + prioridad).
   * Sin subscribe(): no hay nada que cancelar, por tanto no puede haber fuga de memoria,
   * y reacciona también cuando el servicio cambia un estado (no solo al teclear).
   */
  readonly visiblePackages = computed(() =>
    filterPackages(this.packageService.packages(), {
      term: this.normalizedTerm(),
      priority: this.priorityFilter(),
    }),
  );

  constructor() {
    addIcons({ checkmarkCircleOutline, closeCircleOutline, cubeOutline });
  }

  /** Recibe el evento del hijo y delega el cambio en el servicio (única fuente de verdad). */
  onStatusChange(change: StatusChange): void {
    this.packageService.updateStatus(change.id, change.newStatus);
  }

  /** Acciones rápidas por deslizamiento (ion-item-sliding). */
  setStatus(id: string, status: PackageStatus, sliding?: IonItemSliding): void {
    this.packageService.updateStatus(id, status);
    void sliding?.close();
  }
}
