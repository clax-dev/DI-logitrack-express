import type { ComponentFixture } from '@angular/core/testing';
import { TestBed } from '@angular/core/testing';

import type { StatusChange } from '../../models/package.model';
import { MOCK_PACKAGES } from '../../services/package.mock';

import { PackageCardComponent } from './package-card.component';

describe('PackageCardComponent', () => {
  let fixture: ComponentFixture<PackageCardComponent>;
  let component: PackageCardComponent;
  const inTransit = MOCK_PACKAGES.find((p) => p.status === 'IN_TRANSIT')!;

  beforeEach(() => {
    fixture = TestBed.createComponent(PackageCardComponent);
    component = fixture.componentInstance;
    fixture.componentRef.setInput('pkg', inTransit);
    fixture.detectChanges();
  });

  it('pinta el código de seguimiento recibido por input', () => {
    expect(fixture.nativeElement.textContent).toContain(inTransit.trackingCode);
  });

  it('emite {id, newStatus} al marcar como inspeccionado', () => {
    const emitted: StatusChange[] = [];
    component.statusChange.subscribe((e) => emitted.push(e));

    component.mark('INSPECTED');

    expect(emitted).toEqual([{ id: inTransit.id, newStatus: 'INSPECTED' }]);
  });

  it('no emite si el estado no cambia', () => {
    const emitted: StatusChange[] = [];
    component.statusChange.subscribe((e) => emitted.push(e));

    component.mark('IN_TRANSIT');

    expect(emitted).toEqual([]);
  });
});
