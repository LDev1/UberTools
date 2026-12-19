# Radar Zumpango · APK de Android

## Cómo obtener el APK (sin computadora con Android Studio)

1. Crea una cuenta gratis en github.com (si no tienes).
2. Crea un repositorio nuevo (privado está bien) y sube **todo el contenido de esta carpeta**,
   incluida la carpeta oculta `.github`. Lo más fácil es en una computadora o en la
   versión de escritorio del sitio: "Add file" → "Upload files".
3. Entra a la pestaña **Actions**. Verás "Compilar APK" corriendo (tarda ~5-8 min).
   Si no arranca solo: "Compilar APK" → "Run workflow".
4. Cuando termine en verde, abre esa ejecución y baja **Radar-Zumpango-apk** (viene en .zip).
   Dentro está `app-debug.apk`.
5. Pásalo al teléfono e instálalo. Android pedirá permitir "instalar apps de origen desconocido".

## Para actualizar la app
Reemplaza `www/index.html` por la versión nueva y vuelve a subirlo: Actions compila otro APK.

## Con Android Studio (opcional)
`npm install` → `npx cap sync android` → abre la carpeta `android/` → Build → Build APK(s).
