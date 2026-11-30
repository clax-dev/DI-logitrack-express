<!-- Respuesta textual de Gemini (modelo gemini-3.5-flash, vía API) el 28/11/2026. Sin editar. -->

Aquí tienes la solución completa y reactiva implementada para **Angular con componentes Standalone** e **Ionic**.

Para este patrón reactivo utilizamos un `Subject` de RxJS como emisor de eventos de búsqueda y transformamos ese flujo directamente hacia un `Observable` que consumiremos en el HTML mediante el pipe `async` (o las nuevas directivas de Angular `@for`).

### 1. Modelo/Interfaz (Contexto)
Asumimos que tu interfaz `WarehousePackage` tiene una estructura similar a esta:

```typescript
export interface WarehousePackage {
  id?: string;
  trackingCode: string;
  priority: 'low' | 'medium' | 'high';
  status: string;
}
```

---

### 2. Componente TypeScript (`home.page.ts`)

```typescript
import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { 
  IonHeader, IonToolbar, IonTitle, IonContent, 
  IonSearchbar, IonList, IonItem, IonLabel, IonBadge 
} from '@ionic/angular/standalone';
import { Subject, Observable, debounceTime, distinctUntilChanged, switchMap, startWith } from 'rxjs';
import { PackageService } from '../services/package.service'; // Ajusta la ruta a tu servicio
import { WarehousePackage } from '../interfaces/package.interface'; // Ajusta la ruta a tu interfaz

@Component({
  selector: 'app-home',
  templateUrl: 'home.page.html',
  styleUrls: ['home.page.scss'],
  standalone: true,
  imports: [
    CommonModule,
    IonHeader, IonToolbar, IonTitle, IonContent, 
    IonSearchbar, IonList, IonItem, IonLabel, IonBadge
  ],
})
export class HomePage implements OnInit {
  // Inyección de dependencias moderna
  private packageService = inject(PackageService);

  // Subject para capturar las entradas del searchbar
  private searchSubject$ = new Subject<string>();

  // Observable que contendrá el resultado filtrado
  public packages$!: Observable<WarehousePackage[]>;

  ngOnInit() {
    // Configuración del flujo reactivo
    this.packages$ = this.searchSubject$.pipe(
      startWith(''), // Emite una cadena vacía al inicio para cargar todos los paquetes
      debounceTime(300), // Espera 300ms tras la última tecla presionada
      distinctUntilChanged(), // Ignora si el término de búsqueda es idéntico al anterior
      switchMap((searchTerm: string) => 
        // Cancela la suscripción/petición anterior si entra un nuevo término
        this.packageService.getPackagesByTracking(searchTerm)
      )
    );
  }

  // Método capturador del evento del ion-searchbar
  onSearchChange(event: CustomEvent) {
    const value = event.detail.value ?? '';
    this.searchSubject$.next(value.trim());
  }
}
```

---

### 3. Plantilla HTML (`home.page.html`)

> **Nota:** Se utiliza `debounce="0"` en el `<ion-searchbar>` para desactivar el debounce nativo de Ionic y permitir que **RxJS tome el control total del tiempo de espera**.

```html
<ion-header [translucent]="true">
  <ion-toolbar color="primary">
    <ion-title>
      Paquetes en Almacén
    </ion-title>
  </ion-toolbar>
  <ion-toolbar>
    <!-- debounce="0" delega el control del debounce a RxJS -->
    <ion-searchbar 
      placeholder="Buscar por código de rastreo..." 
      [debounce]="0"
      (ionInput)="onSearchChange($event)">
    </ion-searchbar>
  </ion-toolbar>
</ion-header>

<ion-content [fullscreen]="true">

  <!-- Uso del pipe async con la sintaxis de control de flujo de Angular (@if y @for) -->
  @if (packages$ | async; as packages) {
    <ion-list>
      @for (pkg of packages; track pkg.trackingCode) {
        <ion-item>
          <ion-label>
            <h2><strong>Tracking:</strong> {{ pkg.trackingCode }}</h2>
            <p>Estado: {{ pkg.status }}</p>
          </ion-label>
          <ion-badge slot="end" [color]="pkg.priority === 'high' ? 'danger' : 'medium'">
            {{ pkg.priority }}
          </ion-badge>
        </ion-item>
      } @empty {
        <ion-item lines="none">
          <ion-label class="ion-text-center">
            <p>No se encontraron paquetes con ese código.</p>
          </ion-label>
        </ion-item>
      }
    </ion-list>
  }

</ion-content>
```

---

### 4. Ejemplo del Servicio (`package.service.ts`)
En caso de que necesites ver cómo debe responder el servicio (ya sea filtrado en cliente o backend):

```typescript
import { Injectable } from '@angular/core';
import { Observable, of } from 'rxjs';
import { map } from 'rxjs/operators';
import { WarehousePackage } from '../interfaces/package.interface';

@Injectable({
  providedIn: 'root'
})
export class PackageService {
  // Lista simulada de paquetes
  private mockPackages: WarehousePackage[] = [
    { trackingCode: 'TRK-1001', priority: 'high', status: 'En Tránsito' },
    { trackingCode: 'TRK-1002', priority: 'low', status: 'Recibido' },
    { trackingCode: 'TRK-2001', priority: 'medium', status: 'En Inspección' },
    { trackingCode: 'TRK-3005', priority: 'high', status: 'Retenido' },
  ];

  getPackagesByTracking(term: string): Observable<WarehousePackage[]> {
    return of(this.mockPackages).pipe(
      map(packages => 
        packages.filter(pkg => 
          pkg.trackingCode.toLowerCase().includes(term.toLowerCase())
        )
      )
    );
    
    // NOTA: Si hicieras una petición HTTP a una API Backend seria así:
    // return this.http.get<WarehousePackage[]>(`/api/packages?tracking=${term}`);
  }
}
```

### Explicación de los Operadores RxJS utilizados:
1. **`startWith('')`**: Garantiza que al cargar la pantalla por primera vez se dispare el flujo mostrando todos los paquetes sin esperar interacción del usuario.
2. **`debounceTime(300)`**: Espera a que el usuario deje de escribir durante 300 milisegundos antes de emitir el valor. Evita llamadas innecesarias por cada tecla presionada.
3. **`distinctUntilChanged()`**: Evita ejecutar la búsqueda si el valor ingresado es exactamente igual al anterior (por ejemplo, si el usuario presiona borrar y vuelve a escribir la misma letra rápidamente).
4. **`switchMap(...)`**: Cancela cualquier búsqueda previa en progreso (si la hubiese) y se suscribe al nuevo Observable del servicio con el último término de búsqueda. Excelente para evitar problemas de concurrencia ("race conditions").
