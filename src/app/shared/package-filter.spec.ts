import { MOCK_PACKAGES } from '../services/package.mock';

import { filterPackages, normalizeTerm } from './package-filter';

describe('package-filter', () => {
  it('normaliza espacios, mayúsculas y null', () => {
    expect(normalizeTerm('  ltk-a7 ')).toBe('LTK-A7');
    expect(normalizeTerm(null)).toBe('');
  });

  it('sin criterios devuelve todos los paquetes', () => {
    expect(filterPackages(MOCK_PACKAGES, { term: '', priority: 'ALL' }).length).toBe(MOCK_PACKAGES.length);
  });

  it('combina búsqueda y prioridad', () => {
    const result = filterPackages(MOCK_PACKAGES, { term: 'LTK-D8', priority: 'CRITICAL' });
    expect(result.map((p) => p.trackingCode)).toEqual(['LTK-D8Q4-ES']);
  });

  it('no muta el array de entrada', () => {
    const copy = [...MOCK_PACKAGES];
    filterPackages(MOCK_PACKAGES, { term: 'X', priority: 'LOW' });
    expect(MOCK_PACKAGES).toEqual(copy);
  });
});
