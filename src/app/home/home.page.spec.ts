import type { ComponentFixture } from '@angular/core/testing';
import { TestBed } from '@angular/core/testing';

import { InMemoryPackageRepository } from '../services/in-memory-package.repository';
import { MOCK_PACKAGES } from '../services/package.mock';
import { PackageRepository } from '../services/package.repository';
import { PackageService } from '../services/package.service';

import { HomePage } from './home.page';

describe('HomePage', () => {
  let component: HomePage;
  let fixture: ComponentFixture<HomePage>;

  beforeEach(async () => {
    TestBed.configureTestingModule({
      providers: [{ provide: PackageRepository, useClass: InMemoryPackageRepository }],
    });
    await TestBed.inject(PackageService).ready;
    fixture = TestBed.createComponent(HomePage);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('se crea y muestra todos los paquetes', () => {
    expect(component).toBeTruthy();
    expect(component.visiblePackages().length).toBe(MOCK_PACKAGES.length);
  });

  it('filtra por prioridad', () => {
    component.priorityFilter.set('CRITICAL');
    expect(component.visiblePackages().every((p) => p.priority === 'CRITICAL')).toBe(true);
  });

  it('busca por trackingCode sin distinguir mayúsculas', () => {
    component.searchTerm.set('ltk-a7k2');
    expect(component.visiblePackages().map((p) => p.trackingCode)).toEqual(['LTK-A7K2-ES']);
  });
});
