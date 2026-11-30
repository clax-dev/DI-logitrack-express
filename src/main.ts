import { bootstrapApplication } from '@angular/platform-browser';
import {
  RouteReuseStrategy,
  provideRouter,
  withComponentInputBinding,
  withPreloading,
  PreloadAllModules,
} from '@angular/router';
import { IonicRouteStrategy, provideIonicAngular } from '@ionic/angular';

import { AppComponent } from './app/app.component';
import { routes } from './app/app.routes';
import { PackageRepository } from './app/services/package.repository';
import { ResilientPackageRepository } from './app/services/resilient-package.repository';

bootstrapApplication(AppComponent, {
  providers: [
    // Único sitio donde se decide de dónde salen los datos (cambiar aquí = cambiar de BD).
    // Supabase con plan B: si no responde, datos de demostración en memoria.
    { provide: PackageRepository, useExisting: ResilientPackageRepository },
    { provide: RouteReuseStrategy, useClass: IonicRouteStrategy },
    provideIonicAngular(),
    provideRouter(routes, withPreloading(PreloadAllModules), withComponentInputBinding()),
  ],
});
