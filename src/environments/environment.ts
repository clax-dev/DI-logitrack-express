// Clave publishable: puede ir en el frontend. La seguridad la ponen las políticas RLS
// y los permisos por columna de la tabla warehouse_packages (ver repo DI-supabase).
export const environment = {
  production: false,
  supabaseUrl: 'https://diwlbtqmfrdfniwlhfgq.supabase.co',
  supabaseKey: 'sb_publishable_hMAwXb1iSkVQQLxtpYHWwA_3Ov7wwbe',
};
